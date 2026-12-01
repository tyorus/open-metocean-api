# Provider architecture

**Document type:** Design proposal  
**Implementation status:** Not implemented

## Pattern

Upstream sources differ in formats, datums, licenses, and access methods. The design uses:

1. **Provider interfaces (ports)** — small contracts such as a tide-prediction provider that return domain objects.
2. **Provider adapters** — concrete integrations that speak HTTP, NetCDF, or station APIs.

Public API clients never receive raw vendor JSON as the canonical contract.

## Adapter duties

- Parse and validate upstream responses
- Normalize timestamps to UTC
- Map native variable names to canonical codes
- Attach provenance (`provider_id`, dataset/model identifiers, native variable, resolution when known)
- Attach required attribution strings
- Surface upstream rate limits, timeouts, and schema failures as typed errors

## Initial interfaces (proposed)

| Interface | Purpose | Notes |
|---|---|---|
| Tide prediction provider | Point time series of sea level / tidal elevation | First interface to implement |
| Constituent provider | Harmonic constants at a point | Only after a licensed model is confirmed |
| Observation provider | Station water levels | Station-based; separate from point forecast APIs |

Avoid a general plugin framework until multiple adapters exist and duplication is proven.

## Provider catalog

Research summaries and licensing caveats live in [Provider catalog](../data/provider-catalog.md). Appearance in that catalog does **not** mean an adapter is implemented.
