# API overview

**Document type:** Design proposal  
**Implementation status:** Endpoints are **not implemented** in this repository

## Intent

Provide a versioned JSON HTTP API for metocean resources, starting with tides and sea level, using provider-independent response shapes.

## Proposed resource families

| Resource | Intent |
|---|---|
| Health | Process liveness |
| Providers | Discover configured logical providers |
| Datasets | Discover known datasets/models |
| Tide predictions | Point time series |
| Tide events | High/low water (later) |
| Tide constituents | Harmonic constants (later; license-gated) |
| Tide observations | Station observations (later) |

Illustrative paths under consideration:

```text
GET /health
GET /api/v1/providers
GET /api/v1/datasets
GET /api/v1/tides/predictions
GET /api/v1/tides/events
GET /api/v1/tides/constituents
GET /api/v1/tides/observations
```

These paths are **design proposals**. They are not available as a running service from this repository today.

## Design constraints

- Canonical schemas follow the [scientific data model](../data/scientific-data-model.md)
- Include provenance, attribution, and warnings
- Prefer additive evolution within a major version; breaking changes require a new major version path

See [API conventions](conventions.md).
