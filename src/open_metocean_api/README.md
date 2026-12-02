# Technical README — `open_metocean_api`

Main Python package for Open Metocean API. This document describes the **source layout**, **runtime flow**, and **current implementation boundaries** at the code level.

Project-level design docs: [`docs/index.md`](../../docs/index.md). UHSLC workflow: [`docs/development/uhslc-acquisition.md`](../../docs/development/uhslc-acquisition.md).

## Implementation status

| Area | Status |
|---|---|
| FastAPI app factory | Implemented |
| Environment-based config | Implemented (`DATABASE_URL`, `DATA_DIR`, …) |
| Health endpoints | Implemented |
| UHSLC RQ adapter + CLI acquire | Implemented (allow-list) |
| PostgreSQL catalog + Parquet store | Implemented |
| Stations + local observations API | Implemented |
| Provider `Protocol` | Implemented (interface) |
| EOT20 / GOT / NOAA adapters | Not implemented |
| Auth / billing / cloud deploy | Not implemented |

## Package structure

```text
open_metocean_api/
├── main.py / config.py / cli.py
├── api/v1/          # health, stations, observations
├── application/     # ObservationService
├── adapters/uhslc/  # stations, mapping, ERDDAP client
├── domain/models/   # canonical scientific models
├── infrastructure/  # db (SQLAlchemy) + Parquet storage
└── schemas/         # HTTP response models
```

## Layer rules

- Provider-native formats stay inside `adapters/`
- `domain` must not depend on FastAPI or HTTPX
- API serving reads local storage; acquisition is a separate CLI workflow
- Database access goes through `infrastructure.db.repository`

## Configuration

| Env var | Default (dev) |
|---|---|
| `APP_NAME` | `Open Metocean API` |
| `APP_ENV` | `local` |
| `LOG_LEVEL` | `INFO` |
| `DATABASE_URL` | local PostgreSQL URL |
| `DATA_DIR` | `data` |

## Endpoints

| Method | Path | Notes |
|---|---|---|
| GET | `/health`, `/api/v1/health` | Liveness |
| GET | `/api/v1/stations` | Allow-list / catalog |
| GET | `/api/v1/stations/{station_id}` | Station detail |
| GET | `/api/v1/sea-level/observations` | Local UHSLC series only |

## CLI

```bash
open-metocean list-stations
open-metocean seed-stations
open-metocean acquire-uhslc --station-id uhslc-161 \
  --start 2020-01-01T00:00:00Z --end 2020-01-02T00:00:00Z
```

## Tests

```bash
pytest
```

Includes UHSLC mapping, fixture ERDDAP JSON, catalog repository (SQLite), and API contract tests. CI does not call live UHSLC.
