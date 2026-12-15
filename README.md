# Open Metocean API

Open Metocean API is a project to build unified, developer-friendly access to metocean data—starting with tides and sea level—while preserving scientific context, provenance, and upstream licensing constraints.

Metocean datasets are scattered across forecast APIs, harmonic tide models, and station networks. Each source uses different formats, vertical references, and terms of use. This project aims to provide a consistent interface over those sources without pretending incompatible measurements are interchangeable.

## Core ideas

- **Unified access** — a stable API shape across multiple upstream providers
- **Canonical scientific model** — provider-independent variables, units, times (UTC), and metadata
- **Provider adapters** — isolate upstream formats behind clear boundaries
- **Provenance and attribution** — every series should say where it came from and how to credit it
- **Honest limitations** — coastal skill, datum gaps, and non-navigation warnings stay visible

## Data domains

**Initial focus:** tides and sea-level related products (observations first; predictions and other products as justified).

**Possible later domains:** ocean currents, waves, wind, sea-surface temperature, and other metocean variables. These are not claimed as available features today.

Geographic interest begins with Indonesia, but the design should not hard-code a single region.

## Current status

The repository includes a runnable FastAPI foundation with:

- Health endpoints
- UHSLC Research Quality hourly observation acquisition for a curated Indonesia/SEA allow-list
- Local Parquet storage + Parquet catalog (stations, ingest state, provenance)
- `GET /api/v1/stations`, `GET /api/v1/locations/nearest-station`, and `GET /api/v1/sea-level/observations` (serves **local** data only)
- Local EOT20 harmonic predictions via `GET /api/v1/tides/predictions` and constituent inventory via `GET /api/v1/tides/constituents`
- Automated fixture-based tests and CI

Not implemented yet: GOT/FES/TPXO, NOAA adapter, cloud deployment, authentication, or billing.

Original project source code is licensed under the [GNU Affero General Public License v3.0 or later](LICENSE) (**AGPL-3.0-or-later**).

Upstream dataset and API terms remain those of their publishers and are separate from the AGPL. UHSLC terms: free redistribution; not for legal use; no warranty.

## Local development

Requires Python 3.12+. No database server is required (Parquet catalog under `DATA_DIR/catalog`).

```bash
python -m pip install -e ".[dev]"
cp .env.example .env
open-metocean seed-stations
uvicorn open_metocean_api.main:app --reload
```

Acquire data before calling the observations API — see [docs/development/uhslc-acquisition.md](docs/development/uhslc-acquisition.md).

Then open:

- Health: http://127.0.0.1:8000/health
- Stations: http://127.0.0.1:8000/api/v1/stations
- Interactive OpenAPI (FastAPI Swagger UI): http://127.0.0.1:8000/docs

Quality checks:

```bash
ruff check .
ruff format --check .
pyright
pytest
```

Optional environment variables are listed in [`.env.example`](.env.example). Do not commit a real `.env` with secrets.

## Documentation

Published site (GitHub Pages, built with Zensical): **https://tyorus.github.io/open-metocean-api/**

| Topic | Link |
|---|---|
| Docs home | [docs/index.md](docs/index.md) |
| North star | [docs/project/north-star.md](docs/project/north-star.md) |
| UHSLC acquisition | [docs/development/uhslc-acquisition.md](docs/development/uhslc-acquisition.md) |
| Architecture | [docs/architecture/overview.md](docs/architecture/overview.md) |
| Scientific data model | [docs/data/scientific-data-model.md](docs/data/scientific-data-model.md) |
| Licensing matrix | [docs/data/licensing-and-redistribution.md](docs/data/licensing-and-redistribution.md) |
| API | [docs/api/overview.md](docs/api/overview.md) |
| ADRs | [docs/adr/README.md](docs/adr/README.md) |
| Contributing | [CONTRIBUTING.md](CONTRIBUTING.md) |
| License | [LICENSE](LICENSE) (AGPL-3.0-or-later) |

## Contributing

Contributions that improve technical accuracy, documentation, tests, and adapters are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

AI-assisted work is allowed under the disclosure rules in the contributing guide. Human review remains mandatory. Scientific correctness and data licensing remain human responsibilities.
