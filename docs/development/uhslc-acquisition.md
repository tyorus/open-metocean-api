# UHSLC acquisition workflow (R2-A)

**Document type:** Implemented local workflow  
**Implementation status:** Present for curated UHSLC Research Quality hourly observations

This page describes how Open Metocean API acquires and serves **allow-listed** UHSLC Research Quality (RQ) hourly tide-gauge observations. It is not a full-network ingest.

## Pipeline

```text
Allow-list station → UHSLC ERDDAP (or offline fixture)
  → validate/normalize (mm→m, UTC, quality, missing)
  → Parquet on local filesystem
  → PostgreSQL catalog (stations, dataset, ingest_runs, provenance)
  → GET /api/v1/sea-level/observations (local read only)
```

API observation requests **do not** call UHSLC. Acquire data first with the CLI.

## Allow-listed stations

| station_id | UHSLC ID | Name |
|---|---|---|
| `uhslc-161` | 161 | Jakarta |
| `uhslc-160` | 160 | Surabaya |
| `uhslc-163` | 163 | Benoa |
| `uhslc-162` | 162 | Cilacap |
| `uhslc-327` | 327 | Keppel Harbour (Singapore) |
| `uhslc-699` | 699 | Tanjong Pagar (Singapore) |

## Local setup

1. Install: `python -m pip install -e ".[dev]"`  
2. Configure `.env` from `.env.example` (`DATABASE_URL`, `DATA_DIR`).  
3. Run PostgreSQL locally (no cloud). For tests only, SQLite is used automatically.  
4. Apply schema: `alembic upgrade head` (or let the app/CLI create tables via `init_db` for bootstrap).  
5. Seed stations: `open-metocean seed-stations`  
6. Acquire a window (network):

```bash
open-metocean acquire-uhslc --station-id uhslc-161 \
  --start 2020-01-01T00:00:00Z --end 2020-01-02T00:00:00Z
```

Offline fixture path (CI / no network):

```bash
open-metocean acquire-uhslc --station-id uhslc-161 \
  --start 2020-01-01T00:00:00Z --end 2020-01-01T05:00:00Z \
  --fixture tests/fixtures/uhslc/jakarta_rq_sample.json
```

7. Serve: `uvicorn open_metocean_api.main:app --reload`

## Scientific mapping

| Native | Canonical |
|---|---|
| `sea_level` (mm; fill −32767) | `water_level_observed` (m; missing → `null`) |
| UHSLC time | UTC |
| `reference_datum` | preserved; never invented as chart datum |
| quality integers | coarse `verified` / `preliminary` / `raw` / `unknown` |
| product | `product_kind=observation` only |

## Licensing reminders

UHSLC ERDDAP terms: free redistribution; **not intended for legal use**; no warranty. Responses include attribution (Caldwell et al. / NCEI DOI) and mandatory warnings. Not for navigation.

## Out of scope (R2-A)

EOT20 download/prediction, GOT ingest, NOAA adapter, Indonesian agency APIs, cloud deploy, billing.
