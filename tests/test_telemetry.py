from pulsegrid.telemetry import SpanBatch


def test_split_respects_size():
    batch = SpanBatch(size=2)
    spans = list(batch.split([{"kwh": 1}, {"kwh": 2}, {"kwh": 3}]))
    assert [len(span) for span in spans] == [2, 1]
