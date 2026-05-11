import json

from pulsegrid.export import JsonlWriter


def test_jsonl_roundtrip():
    text = JsonlWriter().render([{"meter": "M-1"}])
    assert json.loads(text) == {"meter": "M-1"}
