# Core engine

**Document type:** Design proposal  
**Implementation status:** Not implemented

The “core engine” is the application and domain logic that turns a client request into a canonical metocean series (or an explicit error).

## Intended responsibilities

| Concern | Role |
|---|---|
| Provider adapters | Translate upstream payloads into canonical domain objects |
| Provider selection / routing | Choose which adapter fulfills a request (config or query parameter) |
| Data retrieval | Fetch remote API data or read local model files through adapters |
| Canonical representation | Hold provider-independent variables, units, times, and metadata |
| Normalization | Map native names, units, and timestamps into the canonical model |
| Processing orchestration | Coordinate validation, retrieval, mapping, and warning assembly |
| Error handling | Convert validation, domain-policy, and upstream failures into stable API errors |
| Caching | Optional local cache for upstream GETs or model grids (not required initially) |

## What the engine must preserve

- Product kind (observation vs model forecast/hindcast vs harmonic prediction vs event vs constituents)
- Vertical reference metadata (never invent a chart datum)
- Provenance identifiers and attribution text
- Consumer warnings (for example non-navigation / coastal skill limits) when sources require them

## Deferred concerns

The following are architectural seams, not initial engine features:

- Authentication and API keys
- Subscription entitlements and billing
- Durable multi-tenant persistence (**PostgreSQL** is the intended catalog/metadata store when persistence is introduced — see [ADR 0007](../adr/0007-postgresql-catalog.md) and [storage and processing](storage-and-processing.md); not implemented yet)

Scientific domain types and provider adapters should remain free of billing and plan logic.
