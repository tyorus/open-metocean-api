# Documentation

Technical documentation for **Open Metocean API**.

These pages describe the intended software architecture, scientific data model, provider research, processing principles, and API conventions. Unless a page explicitly states otherwise, content beyond the health scaffold is a **design proposal**.

## Current software status

Implemented in this repository:

- FastAPI application entry point
- `GET /health` and `GET /api/v1/health`
- Typed domain models and a provider protocol
- Automated tests and CI configuration

Not implemented:

- Live provider adapters
- Tide prediction or observation HTTP APIs
- Scientific processing endpoints
- Persistence, authentication, or deployment packaging

## Guides

| Section | Contents |
|---|---|
| [Getting started](getting-started/overview.md) | Local install and current capabilities |
| [Architecture](architecture/overview.md) | Modular layout, core engine, providers, data flow |
| [Data](data/scientific-data-model.md) | Canonical model, provenance, quality, provider catalog |
| [Processing](processing/overview.md) | Normalization and scientific validation principles |
| [API](api/overview.md) | Proposed HTTP conventions and resource shapes |
| [Development](development/testing.md) | Testing and provider-development guidance |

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
