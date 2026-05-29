"""Windowed aggregation helpers."""

from datetime import datetime, timedelta, timezone
from typing import Dict, Iterable, List

from .errors import PulseGridError


class WindowError(PulseGridError):
    """Raised when a window definition is invalid."""


def _utc(stamp: str) -> datetime:
    """Parse an ISO timestamp and normalise it to UTC."""
    return datetime.fromisoformat(stamp).astimezone(timezone.utc)


def _slot(stamp: datetime) -> datetime:
    """Truncate a timestamp to the UTC midnight of its day."""
    return stamp.replace(hour=0, minute=0, second=0, microsecond=0)


def _totals(readings: Iterable[dict]) -> Dict[datetime, float]:
    """Sum the energy of every reading into its day slot."""
    buckets: Dict[datetime, float] = {}
    for reading in readings:
        slot = _slot(_utc(reading["ts"]))
        buckets[slot] = buckets.get(slot, 0.0) + float(reading["kwh"])
    return buckets


def tumbling(readings: Iterable[dict], width: timedelta) -> List[dict]:
    """Aggregate readings into non-overlapping windows aligned to UTC midnight."""
    if width.total_seconds() <= 0:
        raise WindowError("window width must be positive")
    buckets = _totals(readings)
    return [{"ts": slot.isoformat(), "kwh": total} for slot, total in sorted(buckets.items())]
