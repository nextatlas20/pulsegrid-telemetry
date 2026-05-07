"""Windowed aggregation helpers."""

from datetime import datetime, timedelta, timezone
from typing import Dict, Iterable, List

from .errors import PulseGridError


class WindowError(PulseGridError):
    """Raised when a window definition is invalid."""


def tumbling(readings: Iterable[dict], width: timedelta) -> List[dict]:
    """Aggregate readings into non-overlapping windows aligned to UTC midnight."""
    if width.total_seconds() <= 0:
        raise WindowError("window width must be positive")
    buckets: Dict[datetime, float] = {}
    for reading in readings:
        stamp = datetime.fromisoformat(reading["ts"]).astimezone(timezone.utc)
        slot = stamp.replace(hour=0, minute=0, second=0, microsecond=0)
        buckets[slot] = buckets.get(slot, 0.0) + float(reading["kwh"])
    return [{"ts": slot.isoformat(), "kwh": total} for slot, total in sorted(buckets.items())]
