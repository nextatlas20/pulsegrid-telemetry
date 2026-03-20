"""Exporters for downstream systems."""

import csv
import io
from typing import Iterable

READING_COLUMNS = ("meter", "ts", "kwh")


class CsvV1Writer:
    """Write readings in the legacy CSV v1 layout."""

    columns = READING_COLUMNS

    def render(self, readings: Iterable[dict]) -> str:
        buffer = io.StringIO()
        writer = csv.DictWriter(buffer, fieldnames=self.columns)
        writer.writeheader()
        for reading in readings:
            writer.writerow({name: reading.get(name, "") for name in self.columns})
        return buffer.getvalue()


class JsonlWriter:
    """Write one JSON object per line."""

    def render(self, readings: Iterable[dict]) -> str:
        import json

        return "".join(json.dumps(reading, sort_keys=True) + "\n" for reading in readings)
