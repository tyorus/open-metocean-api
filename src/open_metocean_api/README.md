# Technical README — `open_metocean_api`

Main Python package for Open Metocean API. This document describes the **source layout**, **runtime flow**, and **current implementation boundaries** at the code level—not product marketing.

Project-level design docs: [`docs/index.md`](../../docs/index.md).

## Implementation status

| Area | Status |
|---|---|
| FastAPI app factory | Implemented |
| Environment-based config | Implemented |
| `GET /health`, `GET /api/v1/health` | Implemented |
| Domain models (coordinates, series, provenance) | Implemented |
| Provider `Protocol` | Implemented (interface only) |
| Real provider adapters (Open-Meteo, etc.) | Not implemented |
| Tide prediction/observation endpoints | Not implemented |
| Persistence / auth / billing | Not implemented |

## Package structure

```text
open_metocean_api/
├── README.md                 # this document
├── __init__.py               # __version__
├── main.py                   # create_app(), app object
├── config.py                 # Settings (pydantic-settings)
├── api/
│   ├── health.py             # GET /health
│   └── v1/
│       ├── router.py         # /api/v1 prefix
│       └── health.py         # GET /api/v1/health
├── schemas/
│   └── health.py             # HTTP response schemas
├── core/
│   └── exceptions.py         # AppError + JSON error handlers
└── domain/
    ├── models/
    │   └── metocean.py       # canonical scientific models
    └── providers/
        └── base.py           # MetoceanProvider Protocol
```

## Layer responsibility map

```mermaid
flowchart TB
  subgraph apiLayer [API_Layer]
    HealthRoot[api.health]
    HealthV1[api.v1.health]
    Schemas[schemas.health]
  end
  subgraph appCore [App_Core]
    Main[main.create_app]
    Config[config.Settings]
    Errors[core.exceptions]
  end
  subgraph domainLayer [Domain_Layer]
    Models[domain.models.metocean]
    ProviderPort[domain.providers.base]
  end
  Client[HTTP_Client] --> HealthRoot
  Client --> HealthV1
  HealthRoot --> Schemas
  HealthV1 --> Schemas
  Main --> Config
  Main --> Errors
  Main --> HealthRoot
  Main --> HealthV1
  ProviderPort --> Models
```

Dependency rules:

- `api` and `schemas` may depend on FastAPI/Pydantic for HTTP.
- `domain` must **not** depend on FastAPI, HTTPX, or external provider schemas.
- Future provider adapters will depend on `domain`, not the reverse.

## Application bootstrap

When the process starts (`uvicorn open_metocean_api.main:app`):

```mermaid
sequenceDiagram
  participant Uvicorn
  participant Main as main.py
  participant Settings as config.Settings
  participant FastAPI
  participant Handlers as exception_handlers
  participant Routers as api_routers
  Uvicorn->>Main: import app
  Main->>Main: create_app()
  Main->>Settings: get_settings()
  Settings-->>Main: Settings
  Main->>FastAPI: FastAPI(title, version)
  Main->>Handlers: register_exception_handlers
  Main->>Routers: include /health and /api/v1
  Main-->>Uvicorn: app ready to serve requests
```

Entry points:

- Factory: `create_app(settings: Settings | None = None) -> FastAPI`
- Module instance: `app = create_app()` (used by uvicorn)
- Package version: `open_metocean_api.__version__` (currently `0.1.0`)

## Configuration

File: [`config.py`](config.py)

| Env var | Field | Default |
|---|---|---|
| `APP_NAME` | `app_name` | `Open Metocean API` |
| `APP_ENV` | `app_env` | `local` |
| `LOG_LEVEL` | `log_level` | `INFO` |

Notes:

- Loaded from the environment / optional `.env` (see [`.env.example`](../../.env.example)).
- No secrets are required for the current health-only scaffold.
- `get_settings()` is cached with `lru_cache`.

## Current request flow (health)

Available endpoints:

| Method | Path | Purpose |
|---|---|---|
| GET | `/health` | Process liveness |
| GET | `/api/v1/health` | Liveness under the versioned API contract |
| GET | `/docs` | Swagger UI (FastAPI built-in) |
| GET | `/openapi.json` | OpenAPI schema |

```mermaid
sequenceDiagram
  participant Client
  participant Uvicorn
  participant Router as health_router
  participant Schema as HealthResponse
  Client->>Uvicorn: GET /health
  Uvicorn->>Router: dispatch
  Router->>Schema: HealthResponse(status, version)
  Schema-->>Client: 200 JSON
```

Example response:

```json
{
  "status": "ok",
  "version": "0.1.0"
}
```

Important: health does **not** check external providers, databases, or metocean data readiness. That is intentional—those components do not exist yet.

## Error handling

File: [`core/exceptions.py`](core/exceptions.py)

```mermaid
flowchart LR
  RaiseAppError[Raise_AppError] --> Handler[app_error_handler]
  Handler --> Envelope["JSON error envelope"]
```

Public envelope:

```json
{
  "error": {
    "code": "validation_error",
    "message": "Human readable summary",
    "details": {}
  }
}
```

`AppError` carries `code`, `message`, `status_code`, and `details`. Handlers are registered in `create_app()`.

## Domain model

File: [`domain/models/metocean.py`](domain/models/metocean.py)

Conventions already established in code:

- Coordinates: WGS84 lat/lon (`[-90,90]`, `[-180,180]`)
- `DataPoint.time`: must be timezone-aware; normalized to UTC
- Units: explicit strings; no silent conversion
- Missing values: `value=None`, not fake numeric sentinels
- Vertical reference: may be `None` when unknown; never invent a chart datum

```mermaid
classDiagram
  class Coordinates {
    float latitude
    float longitude
    string horizontal_datum
  }
  class VariableQuantity {
    string code
    string unit
    string description
  }
  class Provenance {
    string provider_id
    string dataset_id
    bool is_synthetic
  }
  class DataPoint {
    datetime time
    float value
    string quality
  }
  class TimeSeries {
    string product_kind
    string vertical_reference
    list warnings
  }
  TimeSeries --> Coordinates : location
  TimeSeries --> VariableQuantity : variable
  TimeSeries --> Provenance : provenance
  TimeSeries --> DataPoint : points
```

Supported `product_kind` values: `observation`, `model_forecast`, `model_hindcast`, `harmonic_prediction`, `tidal_event`, `constituent_set`, `synthetic`.

## Provider abstraction (no live adapters yet)

File: [`domain/providers/base.py`](domain/providers/base.py)

```mermaid
flowchart TB
  API[Future_API_route] --> AppService[Future_application_service]
  AppService --> Port[MetoceanProvider_Protocol]
  Port --> AdapterA[Future_OpenMeteoAdapter]
  Port --> AdapterB[Future_OtherAdapter]
  AdapterA --> UpstreamA[External_API_or_dataset]
  AdapterB --> UpstreamB[External_API_or_dataset]
  AdapterA --> Canonical[TimeSeries_domain]
  AdapterB --> Canonical
  Canonical --> API
```

`MetoceanProvider` contract:

- `metadata -> ProviderMetadata`
- `get_series(location, start=, end=, variable_code=) -> TimeSeries`

Future implementation rules:

1. Keep provider-native formats inside the adapter
2. Provenance is mandatory
3. Units must be explicit
4. Missing values stay `None`
5. Synthetic/test data must set `provenance.is_synthetic=True`

A test double lives only in `tests/unit/test_provider_protocol.py`—it is **not** mounted on the public API.

## Target future flow (not implemented)

The diagram below is an **architecture plan**, not current runtime behavior.

```mermaid
sequenceDiagram
  participant Client
  participant API as api.v1.tides
  participant App as application_service
  participant Port as MetoceanProvider
  participant Adapter as provider_adapter
  participant Upstream as external_source
  Client->>API: GET predictions lat lon window
  API->>App: validate query
  App->>Port: get_series
  Port->>Adapter: implement
  Adapter->>Upstream: fetch native payload
  Upstream-->>Adapter: provider JSON or NetCDF
  Adapter-->>App: TimeSeries canonical
  App-->>API: series plus warnings
  API-->>Client: JSON public contract
```

## Running this package

From the repository root (after `python -m pip install -e ".[dev]"`):

```bash
uvicorn open_metocean_api.main:app --reload --host 127.0.0.1 --port 8001
```

The import path uses the **package name** (`open_metocean_api...`), not the filesystem path `src/...`. The `src/` → package mapping is configured in `pyproject.toml` (`[tool.setuptools.packages.find] where = ["src"]`).

## Relevant tests

| Test | Focus |
|---|---|
| `tests/integration/test_health_api.py` | HTTP health |
| `tests/integration/test_app_openapi.py` | app init + OpenAPI paths |
| `tests/unit/test_domain_models.py` | coordinate/time/missing validation |
| `tests/unit/test_provider_protocol.py` | Protocol contract + synthetic double |

```bash
pytest
```

## Scientific and technical limitations (intentional)

- No tide/harmonic calculations in this package yet
- No geographic coverage claims from the runtime API
- No universal vertical-datum transform
- Health ≠ provider readiness
- OpenAPI currently exposes only health routes

## Suggested next files to read

1. [`main.py`](main.py) — application wiring
2. [`api/v1/router.py`](api/v1/router.py) — versioned route registration
3. [`domain/models/metocean.py`](domain/models/metocean.py) — canonical data contract
4. [`domain/providers/base.py`](domain/providers/base.py) — provider port
5. [`../../docs/architecture/overview.md`](../../docs/architecture/overview.md) — project layer design
