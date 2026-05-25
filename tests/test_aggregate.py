from datetime import timedelta

from pulsegrid.aggregate import tumbling


def test_tumbling_groups_by_day():
    readings = [
        {"ts": "2026-03-01T10:05:00+00:00", "kwh": 1.0},
        {"ts": "2026-03-01T22:55:00+00:00", "kwh": 2.0},
    ]
    assert tumbling(readings, timedelta(days=1)) == [
        {"ts": "2026-03-01T00:00:00+00:00", "kwh": 3.0}
    ]


def test_tumbling_handles_dst_rollover():
    readings = [
        {"ts": "2026-03-29T00:30:00+00:00", "kwh": 0.5},
        {"ts": "2026-03-29T01:30:00+01:00", "kwh": 0.5},
    ]
    result = tumbling(readings, timedelta(days=1))
    assert len(result) == 1
    assert result[0]["kwh"] == 1.0
