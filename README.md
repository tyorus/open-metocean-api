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

**Initial focus:** tides and sea-level related products (predictions, and later events, constituents, and observations as justified).

**Possible later domains:** ocean currents, waves, wind, sea-surface temperature, and other metocean variables. These are not claimed as available features today.

Geographic interest begins with Indonesia, but the design should not hard-code a single region.

## Current status

The repository includes a runnable FastAPI foundation with health endpoints, a typed domain foundation, a provider protocol (no live upstream clients), automated tests, and CI configuration.

Not implemented yet: provider integrations, tide prediction APIs, scientific processing endpoints, persistence, authentication, or deployment.

Original project source code is licensed under the [GNU Affero General Public License v3.0 or later](LICENSE) (**AGPL-3.0-or-later**).

Upstream dataset and API terms remain those of their publishers and are separate from the AGPL.

## Local development

Requires Python 3.12+.

```bash
python -m pip install -e ".[dev]"
uvicorn open_metocean_api.main:app --reload
```

Then open:

- Health: http://127.0.0.1:8000/health
- Versioned health: http://127.0.0.1:8000/api/v1/health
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

That site hosts the Markdown guides under `docs/` plus a generated Python API reference from `src/`. It is separate from FastAPI’s interactive OpenAPI UI at `/docs` on a running API process.

Sources in this repository:

- Docs home: **[docs/index.md](docs/index.md)**
- Package-level technical README: **[src/open_metocean_api/README.md](src/open_metocean_api/README.md)**

Preview the static site locally:

```bash
python -m pip install -e ".[docs]"
zensical serve
```

| Topic | Link |
|---|---|
| Architecture | [docs/architecture/overview.md](docs/architecture/overview.md) |
| Scientific data model | [docs/data/scientific-data-model.md](docs/data/scientific-data-model.md) |
| Provider catalog (research) | [docs/data/provider-catalog.md](docs/data/provider-catalog.md) |
| API design proposals | [docs/api/overview.md](docs/api/overview.md) |
| Contributing | [CONTRIBUTING.md](CONTRIBUTING.md) |
| Security reporting | [SECURITY.md](SECURITY.md) |
| Agent instructions | [AGENTS.md](AGENTS.md) |
| License | [LICENSE](LICENSE) (AGPL-3.0-or-later) |

## Contributing

Contributions that improve technical accuracy, documentation, tests, and (later) adapters are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

AI-assisted work is allowed under the disclosure rules in the contributing guide. Cursor and other AI tools are optional. Human review remains mandatory. Scientific correctness and data licensing remain human responsibilities.
