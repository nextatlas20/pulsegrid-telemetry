"""Debug logging helpers."""

import re

_BEARER = re.compile(r"Bearer\s+[A-Za-z0-9\-\._~\+/]+=*")


def redact(message: str) -> str:
    """Strip bearer tokens from a log message."""
    return _BEARER.sub("Bearer [redacted]", message)
