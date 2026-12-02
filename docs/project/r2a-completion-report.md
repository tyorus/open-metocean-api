# R2-A Completion Report — UHSLC SEA Observational Integration

**Document type:** Internal maintainer report (not public docs site)  
**Date:** 2026-12-02  
**Status:** Complete for R2-A scope; awaiting owner review before Track B  
**Deployment:** Not deployed (per authorization)

## 1. Implemented architecture

```text
UHSLC ERDDAP (acquire only)
  → adapters/uhslc (validate/normalize)
  → Parquet under DATA_DIR/observations/
  → PostgreSQL catalog (datasets, stations, ingest_runs)
  → ObservationService
  → GET /api/v1/stations|sea-level/observations
```

Modular monolith preserved. Provider logic isolated under `adapters/uhslc`. No Dask/Zarr. No hidden network on API reads.

## 2. Files and modules changed (high level)

- ADRs 0006/0007/0010/0012 status Accepted + cross-refs
- `adapters/uhslc/{stations,mapping,client}.py`
- `application/observations.py`, `cli.py`
- `infrastructure/db/*`, `infrastructure/storage/observations_parquet.py`
- `api/v1/{stations,observations}.py`, schemas, deps, config, main, router
- Alembic migration `20261202_0001`
- Tests + `tests/fixtures/uhslc/jakarta_rq_sample.json`
- Public docs: acquisition, API, licensing, getting started, README, data-flow, provider catalog

## 3. Database migrations

- `alembic/versions/20261202_0001_r2a_catalog.py` — `datasets`, `stations`, `ingest_runs`
- Bootstrap also via `init_db()` for local/tests

## 4. UHSLC station coverage (allow-list only)

| station_id | UHSLC ID | Name |
|---|---|---|
| uhslc-161 | 161 | Jakarta |
| uhslc-160 | 160 | Surabaya |
| uhslc-163 | 163 | Benoa |
| uhslc-162 | 162 | Cilacap |
| uhslc-327 | 327 | Keppel Harbour |
| uhslc-699 | 699 | Tanjong Pagar |

## 5. Acquisition and storage workflow

CLI `open-metocean acquire-uhslc` windowed fetch → mm→m, UTC, quality map, missing explicit → Parquet + ingest_run with provenance JSON + SHA-256. Duplicate window upserts overwrite storage metadata. API serves overlapping local windows only.

**Format choice:** Parquet for 1-D station series (ADR-0012). NetCDF reserved for grids/models. No Zarr/Dask.

## 6. API endpoint examples

```http
GET /api/v1/stations
GET /api/v1/stations/uhslc-161
GET /api/v1/sea-level/observations?station_id=uhslc-161&start=2020-01-01T00:00:00Z&end=2020-01-01T05:00:00Z
```

Responses include product_kind, variable, units, UTC times, station coords, reference_datum, provider/dataset IDs, attribution, license fields, and mandatory non-legal-use warnings.

## 7. Scientific validation methodology

- Unit conversion: mm → m; fill −32767 → null  
- UTC normalization of ERDDAP times  
- Quality coarse mapping; unknown preserved  
- Station allow-list gate; unexpected `uhslc_id` rejected  
- Product kind fixed to `observation` (no harmonic mix)  
- Chart datum never invented  

## 8. Test results

```text
pytest → 28 passed (2026-12-02, local)
```

CI uses fixtures/SQLite; no live UHSLC dependency.

## 9. Dependency changes

Added: `sqlalchemy`, `psycopg[binary]`, `alembic`, `pyarrow`. Script: `open-metocean`. No Dask/Xarray/Zarr.

## 10. Cost verification

Local-only PostgreSQL + filesystem. Free UHSLC ERDDAP. No cloud DB/object storage, paid APIs, or deploy. Operating cost remains **$0**.

## 11. Documentation updates

Public: UHSLC acquisition, getting started, API overview, provider catalog, licensing matrix (UHSLC + EOT20 acceptance; inventory not wholesale-approved), scientific model status, data-flow, testing, README, package README, ADR notes. Private: this report (+ R1 remain excluded from Zensical).

## 12. GOT license inspection findings

Authorized limited download for README/license inspection only (no ingest).

| Item | Finding |
|---|---|
| Package | GOT4.8 (`got4.8.tar.gz` from GSFC Ocean Tide Models page, accessed 2026-12-02) |
| URL | `https://earth.gsfc.nasa.gov/sites/default/files/2022-07/got4.8.tar.gz` |
| In-package notice | `GOT4.8/README` by R. D. Ray (6 Aug 2007) |
| Explicit license deed | **None** (no CC/GPL/etc. text in README) |
| Usage constraints | Must **not** be used in coastal applications risking life/property; **never** for coastal navigation |
| Distribution context | Public NASA GSFC scientific grids + PERTH3 prediction software |
| Recommendation | Treat as NASA-open scientific distribution with mandatory non-navigation warnings; do **not** claim a Creative Commons deed from this package. No GOT ingest in R2-A. |

Inspection artifacts kept under gitignored `.cache/got-inspection/` (not committed).

## 13. Known limitations

- Small allow-list only; not full UHSLC network  
- API cannot fetch live UHSLC on demand  
- SQLite for tests may drop tzinfo (normalized on read)  
- Station coordinates seed from curated allow-list; reference_datum filled after acquire  
- No chart-datum products; no predictions; no production hardening  
- GOT5.x README not separately inspected (GOT4.8 used as authorized package sample)

## 14. Deployment status

**Not deployed.** Stopped after R2-A + GOT inspection. Await owner review before Track B (EOT20) or further phases.
