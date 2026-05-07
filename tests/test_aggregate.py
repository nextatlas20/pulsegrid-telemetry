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
