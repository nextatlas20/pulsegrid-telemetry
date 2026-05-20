# PulseGrid Telemetry SDK

Python client for the PulseGrid metering platform. Readings are collected from
meters, batched into spans and uploaded to the v3 ingestion API.

## Install

```bash
pip install pulsegrid-telemetry
```

## Quick start

```python
from pulsegrid import Client

client = Client(tenant="acme-utilities", api_key="...")
client.sync_upload([{"meter": "M-1001", "ts": "2026-01-12T10:00:00+00:00", "kwh": 0.42}])
client.close()
```

## Layout

- `src/pulsegrid/client.py` — HTTP transport and upload entry points
- `src/pulsegrid/telemetry.py` — span batching
- `src/pulsegrid/aggregate.py` — windowed aggregation helpers
- `src/pulsegrid/export.py` — exporters for downstream systems
- `tests/` — unit tests

## Sandbox tenant

The `sandbox` tenant accepts synthetic readings and never bills them. Point the
client at the staging host when you want to exercise a full upload cycle:

```python
client = Client(tenant="sandbox", api_key="sandbox-key", base_url="https://staging.api.pulsegrid.io")
```

## Sampling flags

`SpanBatch` accepts a `sample` argument. `sample=1` keeps every reading,
`sample=10` keeps one reading in ten and re-scales the reported energy so the
rollup stays comparable. The staging tenant ignores sampling above 100.
