# API conventions

**Document type:** Design proposal  
**Implementation status:** Not implemented

## Cross-cutting conventions

| Topic | Convention |
|---|---|
| Versioning | Versioned resources under `/api/v1`; `/health` unversioned |
| Format | JSON (`application/json`) |
| Time | ISO-8601 UTC with `Z` |
| Coordinates | WGS84 decimal degrees |
| Auth | No authentication in the initial public learning design; future gateway features should avoid breaking resource paths where possible |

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
| 404 | `not_found` | Unknown provider/dataset/station |
| 422 | `unprocessable` | Semantically invalid combination |
| 501 | `not_implemented` | Documented but not yet available |
| 502 | `provider_error` | Upstream failure |
| 503 | `provider_unavailable` | Rate limit / dependency down |

## Tide predictions query parameters (proposed)

| Name | Required | Rules |
|---|---|---|
| `latitude` | yes | -90..90 |
| `longitude` | yes | -180..180 |
| `start` / `end` | yes | UTC; `end` after `start` |
| `provider` | no | Default from configuration |
| `interval` | no | Requested step hint; provider may coerce |
| `timezone` | no | IANA display hint only |

## Example response shape (illustrative)

```json
{
  "location": {"latitude": -6.12, "longitude": 106.85, "horizontal_datum": "WGS84"},
  "variable": "sea_level",
  "unit": "m",
  "vertical_reference": "msl_model",
  "vertical_reference_detail": "Height above global mean sea level as provided by upstream model",
  "product_kind": "model_forecast",
  "points": [
    {"time": "2026-05-01T00:00:00Z", "value": 0.42, "quality": "unknown"}
  ],
  "provenance": {
    "provider_id": "open_meteo",
    "dataset_id": "example_dataset",
    "native_variable": "sea_level_height_msl",
    "spatial_resolution": "0.08 deg",
    "temporal_resolution": "1 h",
    "interpolation_method": "unknown"
  },
  "attribution": "Attribution text required by upstream terms",
  "warnings": [
    "Not for navigation. Coastal accuracy may be limited. Not a chart-datum height."
  ]
}
```

This example is **illustrative**. It is not a live API transcript from this repository.
