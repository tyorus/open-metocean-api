# API conventions

**Document type:** Design proposal  
**Implementation status:** Health endpoints follow versioning conventions; data endpoints are not implemented

## Cross-cutting conventions

| Topic | Convention |
|---|---|
| Versioning | Versioned resources under `/api/v1`; `/health` unversioned |
| Format | JSON (`application/json`) |
| Time | ISO-8601 UTC with `Z` |
| Coordinates | WGS84 decimal degrees |
| Units | SI in body; `unit` field mandatory on series |
| Auth | No authentication in the initial public learning design; future gateway features should avoid breaking resource paths where possible |
| Provenance | Mandatory on every series response |
| License | Expose enough fields for clients to see upstream terms class / attribution |

## Errors

Proposed envelope:

```json
{
  "error": {
    "code": "validation_error",
    "message": "Human-readable summary",
    "details": {}
  }
}
```

| HTTP | `code` | When |
|---|---|---|
| 400 | `validation_error` | Bad parameters |
| 404 | `not_found` | Unknown dataset/station |
| 422 | `unprocessable` | Semantically invalid combination (e.g. product kind vs variable) |
| 501 | `not_implemented` | Documented but not yet available |
| 502 | `provider_error` | Upstream failure |
| 503 | `provider_unavailable` | Rate limit / dependency down |

## Common query rules

| Name | Typical use | Rules |
|---|---|---|
| `latitude` / `longitude` | Point queries | lat −90..90; lon −180..180 |
| `start` / `end` | Time windows | UTC; `end` after `start`; server-side max span TBD per product |
| `dataset_id` | Select source | Must exist in catalog when catalog is authoritative |
| `product_kind` | Sea-level products | Required where multiple kinds share a path |
| `station_id` | Observations | Opaque string; authority disambiguation in metadata |
| `interval` | Hint only | Provider may coerce; actual step in provenance |
| `timezone` | Display hint | Does not change stored UTC times |
| `bbox` | Catalog/station search | `min_lon,min_lat,max_lon,max_lat` |

## Availability behavior

| Situation | Behavior |
|---|---|
| Endpoint not implemented | `501 not_implemented` |
| Dataset known but not ingested | `503` or `404` with clear message (choose one policy per release; document it) |
| Location outside model mask | `422 unprocessable` with warning text |
| Empty observation window | `200` with empty `points` and explanatory warning |
| Upstream NC terms would be violated by this deployment mode | Do not enable route; fail closed at configuration |

## Example response shape (illustrative)

```json
{
  "location": {"latitude": -6.12, "longitude": 106.85, "horizontal_datum": "WGS84"},
  "variable": "tidal_elevation",
  "unit": "m",
  "vertical_reference": "msl_model",
  "vertical_reference_detail": "Astronomical tide relative to model mean sea level",
  "product_kind": "harmonic_prediction",
  "points": [
    {"time": "2026-12-02T00:00:00Z", "value": 0.42, "quality": "unknown"}
  ],
  "provenance": {
    "provider_id": "eot20",
    "dataset_id": "eot20",
    "model_id": "eot20",
    "native_variable": "constituent_synthesis",
    "spatial_resolution": "0.125 deg",
    "temporal_resolution": "1 h",
    "interpolation_method": "bilinear",
    "license_class": "open_data",
    "license_url": "https://creativecommons.org/licenses/by/4.0/"
  },
  "attribution": "Hart-Davis et al. (2021); SEANOE https://doi.org/10.17882/79489",
  "warnings": [
    "Not for navigation. Not a chart-datum height. Coastal skill unvalidated for this location."
  ]
}
```

This example is **illustrative**. It is not a live API transcript from this repository. License URL in the example assumes EOT20 CC-BY confirmation; see [licensing matrix](../data/licensing-and-redistribution.md).

Resource list: [API overview](overview.md).
