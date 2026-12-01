# Scientific data model

**Document type:** Design proposal  
**Implementation status:** Not implemented as code

The public API should expose a **provider-independent** scientific model. Adapters translate upstream payloads into this model.

## Design principles

1. Prefer stable canonical names over mirroring vendor JSON keys.
2. Provenance is mandatory on every series.
3. Do not invent vertical datums; unknown references stay explicit.
4. Observations, model sea level, harmonic predictions, events, and constituents are distinct product kinds.
5. Store and return times in UTC; optional timezones are display hints only.
6. Prefer null for missing samples over magic sentinel values in the public API.

## Location

| Field | Rules |
|---|---|
| `latitude` / `longitude` | WGS84 decimal degrees; lat ∈ [-90, 90], lon preferably ∈ [-180, 180] |
| `horizontal_datum` | Default `WGS84` |
| Station IDs | Separate concept for observation providers |

## Time

- Instants and windows are UTC ISO-8601 (with `Z` in JSON examples).
- Adapters must convert provider-local times before leaving the adapter boundary.
- If conversion is impossible, fail rather than guess.

## Variables and units

| Canonical code | Meaning | Typical unit |
|---|---|---|
| `sea_level` | Sea-surface height relative to a stated vertical reference | m |
| `tidal_elevation` | Harmonic/astronomical tidal elevation relative to a stated reference | m |
| `water_level_observed` | Measured station water level | m |

Prefer SI units for canonical storage. Record units explicitly. Upstream native names belong in provenance (for example `native_variable`).

## Vertical reference

| Field | Notes |
|---|---|
| `vertical_reference` | e.g. `msl_model`, `msl_local`, `chart_datum`, `unknown` |
| `vertical_reference_detail` | Free-text from provider docs |
| Authority codes | Only when known |

Example caveat from Open-Meteo research: `sea_level_height_msl` is height above **global mean sea level**, not LAT or a national chart datum. It must not be labeled as chart datum.

Series with incompatible vertical references must not be silently combined.

## Product kinds

| Kind | Description |
|---|---|
| `observation` | Measured water level |
| `model_forecast` | Modelled future sea level |
| `model_hindcast` | Modelled past sea level |
| `harmonic_prediction` | Elevation from tidal constituents |
| `tidal_event` | Derived high/low water |
| `constituent_set` | Harmonic constants |

## Constituents and events

Constituents carry at least name, amplitude, phase, and phase convention when known. Do not assume a fixed constituent list across models.

Events carry type (`high_water` / `low_water`), UTC time, value, derivation method, and inherit the source series vertical reference.

## Conceptual series envelope

```text
location
variable, unit
vertical_reference (+ detail)
product_kind
points[]: { time, value|null, quality }
provenance
attribution
warnings[]
```

See also [Data provenance](data-provenance.md) and [Data quality](data-quality.md).
