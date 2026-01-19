"""Span batching for meter readings."""

from typing import Iterable, Iterator, List


class SpanBatch:
    """Group readings into upload-sized spans."""

    def __init__(self, size: int = 250) -> None:
        if size <= 0:
            raise ValueError("span size must be positive")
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
