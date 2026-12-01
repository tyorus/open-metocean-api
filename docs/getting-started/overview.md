# Getting started

## What exists today

Open Metocean API is being designed as a unified, provider-independent interface for metocean data, starting with tides and sea level.

You can:

- Install the package in editable mode
- Run the FastAPI app locally
- Call health endpoints and inspect OpenAPI
- Read the technical design documentation under [`docs/`](../index.md) or the published site at https://tyorus.github.io/open-metocean-api/
- Review contribution expectations in [`CONTRIBUTING.md`](https://github.com/tyorus/open-metocean-api/blob/main/CONTRIBUTING.md)

You cannot yet call live tide prediction, observation, or provider-backed data APIs from this repository—those integrations are not implemented.

## Local setup

Requires Python 3.12+.

```bash
python -m pip install -e ".[dev]"
uvicorn open_metocean_api.main:app --reload
```

Useful URLs (local API process):

- Health: http://127.0.0.1:8000/health
- Versioned health: http://127.0.0.1:8000/api/v1/health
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

- Python 3.12+
- FastAPI and Pydantic v2
- HTTPX for future upstream HTTP providers
- Pytest, Ruff, and Pyright
- SQLAlchemy / PostgreSQL only when persistence is justified later
- NumPy/Xarray when model processing requires them later

## Capability matrix

| Capability | Status in this repository |
|---|---|
| Design documentation | Present |
| Published docs site (GitHub Pages / Zensical) | Present |
| Contribution / security / agent guidance | Present |
| Runnable FastAPI health app | Present |
| Live provider integrations | Not present |
| Tide prediction HTTP API | Not present |
| Software license | AGPL-3.0-or-later (`LICENSE`) |

## Suggested reading order

1. [Architecture overview](../architecture/overview.md)
2. [Scientific data model](../data/scientific-data-model.md)
3. [Provider catalog](../data/provider-catalog.md)
4. [API conventions](../api/conventions.md)
5. [Contributing](https://github.com/tyorus/open-metocean-api/blob/main/CONTRIBUTING.md)
