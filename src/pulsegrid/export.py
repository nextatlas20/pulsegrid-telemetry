"""Exporters for downstream systems."""

import json
from typing import Iterable

READING_COLUMNS = ("meter", "ts", "kwh")


class JsonlWriter:
    """Write one JSON object per line."""

    encoding = "utf-8-sig" if __import__("sys").platform == "win32" else "utf-8"

    def render(self, readings: Iterable[dict]) -> str:
        return "".join(json.dumps(reading, sort_keys=True) + "\n" for reading in readings)
