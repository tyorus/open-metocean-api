# Technical README — `open_metocean_api`

Main Python package for Open Metocean API. This document describes the **source layout**, **runtime flow**, and **current implementation boundaries** at the code level.

Project-level design docs: [`docs/index.md`](../../docs/index.md). UHSLC workflow: [`docs/development/uhslc-acquisition.md`](../../docs/development/uhslc-acquisition.md).

## Implementation status

| Area | Status |
|---|---|
| FastAPI app factory | Implemented |
| Environment-based config | Implemented (`DATA_DIR`, `CATALOG_DIR`, `EOT20_DIR`, …) |
| Health endpoints | Implemented |
| UHSLC RQ adapter + CLI acquire | Implemented (allow-list) |
| Parquet catalog + Parquet observation store | Implemented |
| Stations + local observations API | Implemented |
| EOT20 harmonic predictions API | Implemented (local model) |
| Provider `Protocol` | Implemented (interface) |
| GOT / NOAA adapters | Not implemented |
| Auth / billing / cloud deploy | Not implemented |

## Package structure

```text
open_metocean_api/
├── main.py / config.py / cli.py
├── api/v1/          # health, stations, observations, predictions
├── application/     # ObservationService, PredictionService
├── adapters/uhslc/  # stations, mapping, ERDDAP client
├── adapters/eot20/  # extract, synthesize, grid helpers
├── domain/models/   # canonical scientific models
├── infrastructure/  # Parquet catalog + Parquet storage
└── schemas/         # HTTP response models
```

## Layer rules

- Provider-native formats stay inside `adapters/`
- `domain` must not depend on FastAPI or HTTPX
- API serving reads local storage; acquisition is a separate CLI workflow
- Catalog access goes through `infrastructure.catalog.CatalogRepository`

## Configuration

| Env var | Default (dev) |
|---|---|
| `APP_NAME` | `Open Metocean API` |
| `APP_ENV` | `local` |
| `LOG_LEVEL` | `INFO` |
| `DATA_DIR` | `data` |
| `CATALOG_DIR` | `DATA_DIR/catalog` |
| `EOT20_DIR` | `data/eot20/sea` |

## Endpoints

| Method | Path | Notes |
|---|---|---|
| GET | `/health`, `/api/v1/health` | Liveness |
| GET | `/api/v1/stations` | Allow-list / catalog |
| GET | `/api/v1/stations/{station_id}` | Station detail |
| GET | `/api/v1/locations/nearest-station` | Nearest curated station |
| GET | `/api/v1/sea-level/observations` | Local UHSLC series only |
| GET | `/api/v1/tides/predictions` | Local EOT20 synthesis |
| GET | `/api/v1/tides/constituents` | Local EOT20 constituent inventory |

## CLI

```bash
open-metocean list-stations
open-metocean seed-stations
open-metocean acquire-uhslc --station-id uhslc-161 \
  --start 2020-01-01T00:00:00Z --end 2020-01-02T00:00:00Z
open-metocean prepare-eot20 --from-fixture
```

## Tests

```bash
pytest
```

Includes UHSLC mapping, fixture ERDDAP JSON, Parquet catalog repository, EOT20 synthesis, and API contract tests. CI does not call live UHSLC or SEANOE.
