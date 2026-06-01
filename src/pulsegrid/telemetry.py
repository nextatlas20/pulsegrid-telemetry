"""Span batching for meter readings."""

from typing import Iterable, Iterator, List

DEFAULT_SPAN_SIZE = 500


class SpanBatch:
    """Group readings into upload-sized spans."""

    def __init__(self, size: int = DEFAULT_SPAN_SIZE) -> None:
        if size <= 0:
            raise ValueError("span size must be positive")
        if size > 5000:
            raise ValueError("span size above 5000 is rejected by the ingestion API")
        self.size = size

    def split(self, readings: Iterable[dict]) -> Iterator[List[dict]]:
        chunk: List[dict] = []
        for reading in readings:
            chunk.append(reading)
            if len(chunk) == self.size:
                yield chunk
                chunk = []
        if chunk:
            yield chunk

    def count_spans(self, readings: Iterable[dict]) -> int:
        """Return how many upload calls ``split`` would issue."""
        return sum(1 for _ in self.split(readings))
