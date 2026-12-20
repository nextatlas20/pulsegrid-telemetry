# Changelog

All notable changes to the PulseGrid Telemetry SDK are documented here.
The format follows Keep a Changelog and the project adheres to Semantic Versioning.
Section names, section order and entry ordering follow `docs/changelog-policy.md`.

## [3.2.0] - 2026-06-02

### Added

- **client**: retry transient HTTP 503 responses (#412)
- **client**: support custom CA bundles (#437)
- **general**: add an OpenTelemetry bridge (#430)

### Changed

- **aggregate**: split rolling statistics into helpers (#439)
- **telemetry**: upload spans in batches of 500 (#421)

### Deprecated

- **client**: mark sync_upload() for removal in 4.0 (#435)
- **export**: plan removal of the XLSX v1 exporter (#429)

### Removed

- **export**: drop the CSV v1 writer (#418)

### Fixed

- **aggregate**: align window boundaries to UTC midnight (#415)
- **client**: tolerate trailing slashes in tenant URLs (#423)
- **client**: honor proxy environment variables for websocket dial (#426)
- **export**: write the UTF-8 BOM only on Windows (#441)

### Security

- **auth**: scrub bearer tokens from debug logs (#433)

### Documentation

- **readme**: document the sampling flags (#428)

## [3.1.0] - 2026-04-09

### Added

- **aggregate**: support tumbling windows (#313)
- **client**: add connection pooling (#311)
- **export**: add a CSV exporter (#317)

### Fixed

- **client**: retry DNS failures twice before giving up (#315)

### Documentation

- **readme**: add a quickstart for the sandbox tenant (#319)

## [3.0.0] - 2026-02-11

### Added

- **general**: bootstrap the PulseGrid telemetry SDK (#301)
- **telemetry**: add span batching for meter readings (#302)
