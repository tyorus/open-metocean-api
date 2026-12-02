# Scientific data model

**Document type:** Design proposal with partial implementation  
**Implementation status:** Domain types support R2-A UHSLC observations (`observation` / `water_level_observed`) and Track B EOT20 predictions (`harmonic_prediction` / `tidal_elevation`). Other product kinds remain design-only.

The public API should expose a **provider-independent** scientific model. Adapters translate upstream payloads into this model. Fundamentally different measurements must **not** be merged into a single generic “sea level” series.

Related: [provenance](data-provenance.md), [quality](data-quality.md), repository ADR 0011 on product-kind honesty (in `docs/adr/`).

## Design principles

1. Prefer stable canonical names over mirroring vendor JSON keys.
2. Provenance is mandatory on every series.
3. Do not invent vertical datums; unknown references stay explicit.
4. Distinct product kinds for observations, harmonic predictions, anomalies, absolute products, trends, reanalysis, and forecasts.
5. Store and return times in UTC; optional timezones are display hints only.
6. Prefer null for missing samples over magic sentinel values in the public API.
7. Source licensing class and attribution travel with the series.

## Location and identifiers

| Field | Rules |
|---|---|
| `latitude` / `longitude` | WGS84 decimal degrees; lat ∈ [-90, 90], lon preferably ∈ [-180, 180] |
| `horizontal_datum` | Default `WGS84` |
| `station_id` | Opaque string scoped by `station_authority` / provider |
| `dataset_id` / `model_id` | Stable catalog identifiers for grids and harmonic models |
| Spatial resolution | Recorded in provenance when known (degrees or metres) |

## Time

- Instants and windows are UTC ISO-8601 (with `Z` in JSON examples).
- Adapters must convert provider-local times before leaving the adapter boundary.
- If conversion is impossible, fail rather than guess.
- Temporal coverage of the underlying dataset belongs in dataset metadata, not only in the series window.

## Variables and units

| Canonical code | Meaning | Typical unit | Must not be confused with |
|---|---|---|---|
| `tidal_elevation` | Astronomical / harmonic tidal elevation | m | Observed residual water level |
| `water_level_observed` | Measured station water level | m | Model SLA |
| `sea_level_anomaly` | Sea-level anomaly (altimetry/gridded) | m | Absolute sea level |
| `absolute_sea_level` | Absolute / dynamic topography-style height when product defines it | m | Tide-gauge reading |
| `mean_sea_surface` | Mean sea surface product | m | Instantaneous tide |
| `sea_level_trend` | Trend coefficient or trend series | m/year or m | Instantaneous height |
| `sea_level` | Generic SSH **only** when product kind + vertical ref fully disambiguate | m | Prefer more specific codes |

Prefer SI units for canonical storage. Record units explicitly. Upstream native names belong in provenance (`native_variable`).

## Vertical reference

| Field | Notes |
|---|---|
| `vertical_reference` | e.g. `msl_model`, `msl_local`, `chart_datum`, `ellipsoid`, `tide_gauge_zero`, `unknown` |
| `vertical_reference_detail` | Free-text from provider docs |
| Authority codes | Only when known |

Example caveat: Open-Meteo `sea_level_height_msl` is height above **global mean sea level**, not LAT or a national chart datum.

Series with incompatible vertical references must not be silently combined or converted without an authoritative transform recorded in provenance.

## Product kinds

| Kind | Description |
|---|---|
| `observation` | Measured water level (in-situ) |
| `harmonic_prediction` | Elevation from tidal constituents (astronomical tide) |
| `constituent_set` | Harmonic constants |
| `tidal_event` | Derived high/low water |
| `sea_level_anomaly` | Altimetric or gridded SLA product |
| `absolute_sea_level` | Absolute / ADT-style product when scientifically defined |
| `mean_sea_surface` | MSS product |
| `sea_level_trend` | Trend / variability product |
| `model_forecast` | Modelled future sea-surface height |
| `model_hindcast` | Modelled past sea-surface height |
| `reanalysis` | Reanalysis sea-level / SSH field |

**Harmonization rule:** API responses may share an envelope schema, but `product_kind`, `variable`, and `vertical_reference` must remain honest. Clients must not be led to plot SLA and gauge observations as the same quantity without acknowledging differences.

## Quality, methods, licensing in the envelope

| Concern | Representation |
|---|---|
| Quality flags | Per-point `quality` + optional flag codes from source |
| Processing methods | Provenance fields (`interpolation_method`, `prediction_software`, …) |
| Source licensing | `license_class`, `license_url`, `attribution` (see [licensing](licensing-and-redistribution.md)) |
| Limitations | `warnings[]` (coastal skill, not for navigation, NC upstream, …) |

## Constituents and events

Constituents carry at least name, amplitude, phase, and phase convention when known. Do not assume a fixed constituent list across models.

Events carry type (`high_water` / `low_water`), UTC time, value, derivation method, and inherit the source series vertical reference and product lineage.

## Conceptual series envelope

```text
location | station_id
variable, unit
vertical_reference (+ detail)
product_kind
temporal_coverage (optional)
spatial_resolution (optional)
points[]: { time, value|null, quality }
provenance (dataset_id, model_id, versions, methods, native fields)
license_class, license_url (or equivalent provenance fields)
attribution
warnings[]
```

## What this model deliberately does not do

- Universal chart-datum conversion without authoritative transforms  
- Silent blending of astronomical tide, SLA, and gauge observations  
- Navigation-grade or legal-use claims  

See also [Indonesia and SEA coverage](indonesia-southeast-asia-coverage.md) for regional datum gaps.
