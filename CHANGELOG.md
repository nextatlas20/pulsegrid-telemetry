# Changelog

All notable changes to the PulseGrid Telemetry SDK are documented here.
The format follows Keep a Changelog and the project adheres to Semantic Versioning.
Section names, section order and entry ordering follow `docs/changelog-policy.md`.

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
