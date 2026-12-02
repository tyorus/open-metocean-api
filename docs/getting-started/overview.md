# Getting started

## What exists today

Open Metocean API provides a provider-independent interface for metocean data, starting with tides and sea level.

You can:

- Install the package in editable mode
- Seed a curated UHSLC station catalog and acquire RQ hourly observations locally
- Run the FastAPI app and call health, stations, and local observation endpoints
- Read the technical design documentation under [`docs/`](../index.md) or the published site at https://tyorus.github.io/open-metocean-api/
- Review contribution expectations in [`CONTRIBUTING.md`](https://github.com/tyorus/open-metocean-api/blob/main/CONTRIBUTING.md)

Also available: local EOT20 harmonic predictions (`GET /api/v1/tides/predictions`) after preparing the model directory. Not available: GOT/FES/TPXO, NOAA adapter, or cloud deployment.

## Local setup

Requires Python 3.12+. Prefer a local PostgreSQL instance for development (ADR-0007). Automated tests use SQLite.

```bash
python -m pip install -e ".[dev]"
cp .env.example .env
# Edit DATABASE_URL / DATA_DIR as needed
alembic upgrade head
open-metocean seed-stations
uvicorn open_metocean_api.main:app --reload
```

Acquire observations (network) before querying the observations API — see [UHSLC acquisition](../development/uhslc-acquisition.md).

Useful URLs (local API process):

- Health: http://127.0.0.1:8000/health
- Versioned health: http://127.0.0.1:8000/api/v1/health
- Stations: http://127.0.0.1:8000/api/v1/stations
- Interactive OpenAPI (FastAPI): http://127.0.0.1:8000/docs

Project documentation site (GitHub Pages): https://tyorus.github.io/open-metocean-api/

Preview docs locally:

```bash
python -m pip install -e ".[docs]"
zensical serve
```

```bash
ruff check .
ruff format --check .
pyright
pytest
```

## Intended stack

- Python 3.12+, FastAPI, Pydantic v2, HTTPX
- SQLAlchemy + PostgreSQL catalog; Alembic migrations
- Parquet (PyArrow) for station observation series on local disk
- NumPy / Xarray / NetCDF / Zarr when grid/model workloads are introduced; Dask only when justified ([ADR 0006](../adr/0006-scientific-array-stack.md), [ADR 0012](../adr/0012-storage-processing-zero-cost.md))
- Pytest, Ruff, and Pyright

## Capability matrix

| Capability | Status in this repository |
|---|---|
| Design documentation | Present |
| Published docs site (GitHub Pages / Zensical) | Present |
| Runnable FastAPI health + stations + local observations | Present (R2-A allow-list) |
| UHSLC RQ acquisition CLI | Present |
| Local EOT20 harmonic predictions | Present (Track B; prepare dataset first) |
| GOT / NOAA integrations | Not present |
| Tide prediction HTTP API | Not present |
| Software license | AGPL-3.0-or-later (`LICENSE`) |

## Suggested reading order

1. [Architecture overview](../architecture/overview.md)
2. [UHSLC acquisition](../development/uhslc-acquisition.md)
3. [Scientific data model](../data/scientific-data-model.md)
4. [Provider catalog](../data/provider-catalog.md) / [source inventory](../data/source-inventory.md)
5. [Storage and processing](../architecture/storage-and-processing.md)
6. [API conventions](../api/conventions.md)
7. [Implementation roadmap](../project/implementation-roadmap.md)
8. [Contributing](https://github.com/tyorus/open-metocean-api/blob/main/CONTRIBUTING.md)
