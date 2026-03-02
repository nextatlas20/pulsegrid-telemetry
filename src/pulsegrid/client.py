"""HTTP transport for the PulseGrid metering API."""

from typing import Iterable, Mapping

import httpx

from .errors import UploadRejected


class Client:
    """Minimal client for the PulseGrid v3 metering API."""

    def __init__(
        self,
        tenant: str,
        api_key: str,
        base_url: str = "https://api.pulsegrid.io",
        pool_size: int = 20,
    ) -> None:
        self.tenant = tenant
        self._api_key = api_key
        self.base_url = base_url.rstrip("/")
        self._http = httpx.Client(
            timeout=20.0,
            limits=httpx.Limits(max_connections=pool_size, max_keepalive_connections=pool_size),
        )

    def _headers(self) -> Mapping[str, str]:
        return {"Authorization": f"Bearer {self._api_key}", "X-Tenant": self.tenant}

    def sync_upload(self, readings: Iterable[dict]) -> int:
        """Upload readings one at a time and return the accepted count."""
        accepted = 0
        for reading in readings:
            response = self._http.post(
                f"{self.base_url}/v3/readings",
                json=reading,
                headers=self._headers(),
            )
            if response.status_code >= 400:
                raise UploadRejected(response.text)
            accepted += 1
        return accepted

    def close(self) -> None:
        self._http.close()
