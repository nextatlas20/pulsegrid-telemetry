"""HTTP transport for the PulseGrid metering API."""

from typing import Iterable, Mapping

import httpx

from .errors import UploadRejected

DNS_ATTEMPTS = 2
RETRYABLE_STATUS = frozenset({503})


class Client:
    """Minimal client for the PulseGrid v3 metering API."""

    def __init__(
        self,
        tenant: str,
        api_key: str,
        base_url: str = "https://api.pulsegrid.io",
        pool_size: int = 20,
        verify: object = True,
    ) -> None:
        self.tenant = tenant.strip("/")
        self._api_key = api_key
        self.base_url = base_url.rstrip("/")
        self._http = httpx.Client(
            timeout=20.0,
            limits=httpx.Limits(max_connections=pool_size, max_keepalive_connections=pool_size),
            trust_env=True,
            verify=verify,
        )

    def _headers(self) -> Mapping[str, str]:
        return {"Authorization": f"Bearer {self._api_key}", "X-Tenant": self.tenant}

    def _post(self, path: str, payload: dict) -> httpx.Response:
        last_error = None
        for _ in range(DNS_ATTEMPTS):
            try:
                response = self._http.post(
                    f"{self.base_url}{path}", json=payload, headers=self._headers()
                )
            except httpx.ConnectError as error:
                last_error = error
                continue
            if response.status_code in RETRYABLE_STATUS:
                last_error = None
                continue
            return response
        if last_error is not None:
            raise last_error
        raise UploadRejected("ingestion API kept returning 503")

    def sync_upload(self, readings: Iterable[dict]) -> int:
        """Upload readings one at a time and return the accepted count.

        .. deprecated:: 3.2
            ``sync_upload`` will be removed in 4.0; use ``upload_spans`` instead.
        """
        accepted = 0
        for reading in readings:
            response = self._post("/v3/readings", reading)
            if response.status_code >= 400:
                raise UploadRejected(response.text)
            accepted += 1
        return accepted

    def close(self) -> None:
        self._http.close()
