from pulsegrid.export import CsvV1Writer, JsonlWriter


def test_csv_header():
    text = CsvV1Writer().render([{"meter": "M-1", "ts": "t", "kwh": 1.0}])
    assert text.splitlines()[0] == "meter,ts,kwh"


def test_jsonl_roundtrip():
    text = JsonlWriter().render([{"meter": "M-1"}])
    assert text.strip() == '{"meter": "M-1"}'
