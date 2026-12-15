# API overview

**Document type:** Mixed (implemented R2-A endpoints + design proposals)  
**Implementation status:** Health, curated stations, and local UHSLC observations are implemented. Other paths below remain **proposals**.

## Intent

Provide a versioned JSON HTTP API for tides and sea-level resources using provider-independent response shapes while exposing enough metadata for users to understand origin, processing, vertical reference, and licensing.

Canonical schemas follow the [scientific data model](../data/scientific-data-model.md). Conventions: [conventions.md](conventions.md).

## Resource families

| Resource | Path | Status |
|---|---|---|
| Health | `GET /health`, `GET /api/v1/health` | **Implemented** |
| Stations | `GET /api/v1/stations` | **Implemented** (R2-A allow-list) |
| Station detail | `GET /api/v1/stations/{station_id}` | **Implemented** |
| Sea-level observations | `GET /api/v1/sea-level/observations` | **Implemented** (local storage only) |
| Datasets | `GET /api/v1/datasets` | Proposal |
| Dataset detail | `GET /api/v1/datasets/{dataset_id}` | Proposal |
| Tide predictions | `GET /api/v1/tides/predictions` | **Implemented** (local EOT20) |
| Sea-level products | `GET /api/v1/sea-level/products` | Proposal |
| Nearest station | `GET /api/v1/locations/nearest-station` | Proposal |

Illustrative additional paths retained from earlier design drafts (still proposals): `GET /api/v1/providers`, `GET /api/v1/tides/events`, `GET /api/v1/tides/constituents`.

## Endpoint definitions (proposals)

### `GET /api/v1/health`

| Item | Proposal |
|---|---|
| Purpose | Versioned liveness |
| Params | None |
| Response | Status object |
| Errors | 5xx on process failure |
| Serving | Process-local |

### `GET /api/v1/datasets`

| Item | Proposal |
|---|---|
| Purpose | Discover datasets with product kinds and license classes |
| Optional params | `category`, `product_kind`, `bbox`, `license_class` |
| Response | List of dataset summaries (id, title, coverage, license_class, attribution) |
| Availability | Empty list until catalog populated |
| Serving | Parquet catalog when populated (ADR 0013) |

### `GET /api/v1/datasets/{dataset_id}`

| Item | Proposal |
|---|---|
| Purpose | Full metadata: variables, dimensions, resolution, temporal coverage, license URL, vertical ref notes |
| Errors | `404 not_found` |
| Serving | Catalog |

### `GET /api/v1/tides/predictions` (**implemented**, Track B)

| Item | Behaviour |
|---|---|
| Purpose | Point tidal elevation from local EOT20 constituents |
| Required | `lat`, `lon`, `start`, `end` (UTC) |
| Optional | `interval_hours` (default 1) |
| Units | metres (`tidal_elevation`) |
| Product kind | `harmonic_prediction` (never `observation`) |
| Extraction | Nearest valid wet cell; returns selected coordinates + distance |
| Provenance | Model EOT20, DOI `10.17882/79489`, CC BY 4.0, attribution, warnings |
| Errors | `400` invalid coords/range; `422` out of domain / no nearby wet cell; `503` model missing |
| Serving | Local NetCDF only — **no** SEANOE fetch on request |

Prepare the local model first with `open-metocean prepare-eot20` (acquisition guide: `docs/development/eot20-acquisition.md` in the repository).

### `GET /api/v1/sea-level/observations` (**implemented**, R2-A)

| Item | Behaviour |
|---|---|
| Purpose | Station water-level observations from **local** UHSLC RQ storage |
| Required | `station_id`, `start`, `end` (UTC ISO-8601) |
| Units | metres (`water_level_observed`) |
| Product kind | `observation` |
| Response metadata | Provider/dataset IDs, reference datum as provided, attribution, license summary, non-legal-use warnings |
| Errors | `404 station_not_found` / `data_unavailable`; `400 invalid_time_range`; structured `AppError` JSON |
| Serving | Local Parquet + catalog only — **no** hidden UHSLC network call |
| Acquisition | Use `open-metocean acquire-uhslc` first (guide: `docs/development/uhslc-acquisition.md` in the repository) |

Nearest-station lookup and live upstream proxying are **not** implemented.

### `GET /api/v1/sea-level/products`

| Item | Proposal |
|---|---|
| Purpose | Non-tide-gauge sea-level products (SLA, absolute, MSS, trend, reanalysis, forecast) |
| Required | `product_kind`, `latitude`, `longitude`, `start`, `end` (where temporally applicable) |
| Optional | `dataset_id`, `interval` |
| Validation | Reject requests that omit `product_kind`; reject incompatible variable pairing |
| Serving | Lazy subset from NetCDF/Zarr or CMEMS-on-demand with local cache |

### `GET /api/v1/stations` / `GET /api/v1/stations/{station_id}` (**implemented**, R2-A)

| Item | Behaviour |
|---|---|
| Purpose | Curated UHSLC SEA allow-list discovery |
| Response | `station_id`, provider codes, name, country, WGS84 coordinates, optional reference datum / notes |
| Errors | `404 station_not_found` for unknown ids |
| Serving | Parquet catalog when seeded; otherwise static allow-list fallback |
| Filters | Advanced `bbox` / search filters remain proposals |

### `GET /api/v1/locations/nearest-station` (**implemented**)

| Item | Behaviour |
|---|---|
| Purpose | Nearest curated station to a WGS84 point |
| Required | `latitude`, `longitude` |
| Optional | `max_distance_km` |
| Response | Station summary + great-circle `distance_km` |
| Errors | `400 invalid_coordinates` / `invalid_max_distance`; `404 station_not_found` if none within threshold |
| Serving | Haversine scan over Parquet catalog stations when seeded; otherwise static allow-list |

### `GET /api/v1/tides/constituents` (**implemented**, Track B)

| Item | Behaviour |
|---|---|
| Purpose | Inventory of EOT20 ocean-tide constituents in the local model directory |
| Response | Expected constituent names with `available` flags, DOI/license metadata, warnings |
| Errors | `503 model_unavailable` when `EOT20_DIR` has no ocean_tides NetCDF files |
| Serving | Local filesystem only |

## Serving strategy summary

| Family | Initial $0 approach |
|---|---|
| Predictions | On-demand from local constituent subset |
| Observations | Local station extracts (e.g. UHSLC subset) |
| Products | On-demand subset / short cache |
| Catalog / stations | Local Parquet catalog; allow-list fallback for stations before seed |

## Design constraints

- Include provenance, attribution, warnings, and license class on series responses  
- Prefer additive evolution within `/api/v1`  
- Do not hide source-specific scientific differences  

See [API conventions](conventions.md).
