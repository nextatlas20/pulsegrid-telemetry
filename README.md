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
