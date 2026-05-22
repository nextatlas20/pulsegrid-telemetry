"""OpenTelemetry bridge."""

from typing import Iterable, List


class SpanExporter:
    """Convert PulseGrid readings into OpenTelemetry span dictionaries."""

    def __init__(self, service_name: str = "pulsegrid") -> None:
        self.service_name = service_name

    def convert(self, readings: Iterable[dict]) -> List[dict]:
        spans = []
        for reading in readings:
            spans.append(
                {
                    "name": "meter.reading",
                    "attributes": {
                        "service.name": self.service_name,
                        "meter.id": reading.get("meter"),
                        "energy.kwh": reading.get("kwh"),
                    },
                }
            )
        return spans
