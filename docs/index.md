# Documentation

Technical documentation for **Open Metocean API**.

These pages describe the software architecture, scientific data model, provider research, processing principles, and API conventions. Pages distinguish **implemented** behaviour from **design proposals**.

## Current software status

Implemented in this repository:

- FastAPI application entry point
- `GET /health` and `GET /api/v1/health`
- R2-A UHSLC adapter (allow-listed SEA stations), local Parquet storage, Parquet catalog
- Track B EOT20 harmonic predictions from local constituents
- `GET /api/v1/stations`, `GET /api/v1/stations/{station_id}`, `GET /api/v1/locations/nearest-station`, `GET /api/v1/sea-level/observations`, `GET /api/v1/tides/predictions`, `GET /api/v1/tides/constituents`
- Typed domain models and a provider protocol
- Automated fixture-based tests and CI configuration

Not implemented:

- GOT / FES / TPXO acquisition
- NOAA or Indonesian national agency adapters
- Cloud deployment, authentication, or billing

## Guides

| Section | Contents |
|---|---|
| [North star](project/north-star.md) | Project goal and owner authorization for continuing work |
| [Getting started](getting-started/overview.md) | Local install and current capabilities |
| [Architecture](architecture/overview.md) | Modular layout, core engine, providers, data flow, [storage and processing](architecture/storage-and-processing.md) |
| [Data](data/scientific-data-model.md) | Canonical model, provenance, quality, [provider catalog](data/provider-catalog.md), [source inventory](data/source-inventory.md), [licensing](data/licensing-and-redistribution.md), [Indonesia/SEA](data/indonesia-southeast-asia-coverage.md) |
| [Processing](processing/overview.md) | Normalization and scientific validation principles |
| [API](api/overview.md) | HTTP conventions and resource shapes |
| Repository-only documentation | Architecture decision records (ADRs 0001–0013) and contributor/development guides (testing, provider development, UHSLC/EOT20 acquisition) are maintained in the repository under `docs/adr/` and `docs/development/` and are not part of this website. |

## Published documentation site

Hosted docs (GitHub Pages): https://tyorus.github.io/open-metocean-api/

Interactive OpenAPI explorer for a running API instance remains FastAPI’s `/docs` (not this static site).

## Root project files

- [README](https://github.com/tyorus/open-metocean-api/blob/main/README.md)
- [CONTRIBUTING](https://github.com/tyorus/open-metocean-api/blob/main/CONTRIBUTING.md)
- [SECURITY](https://github.com/tyorus/open-metocean-api/blob/main/SECURITY.md)
- [AGENTS](https://github.com/tyorus/open-metocean-api/blob/main/AGENTS.md)
- [LICENSE](https://github.com/tyorus/open-metocean-api/blob/main/LICENSE) (AGPL-3.0-or-later)

License: original source code is **AGPL-3.0-or-later** (repository `LICENSE`). Upstream data/API terms remain separate.
