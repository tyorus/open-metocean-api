# ADR 0011 — Product-kind honesty

## Context

Astronomical tides, gauge observations, sea-level anomalies, absolute products, and forecasts are scientifically distinct. Clients are harmed if they are silently blended.

## Decision

Require distinct **product kinds** (and sufficiently specific variables/vertical references) in the canonical model and API. Do not combine incompatible measurements into one generic sea-level series.

## Status

Accepted

## Consequences

- More endpoints or discriminated responses instead of one “sea level” blob  
- Validation rejects incompatible parameter combinations  
- Documentation must explain differences ([scientific data model](../data/scientific-data-model.md))  

## Alternatives

- Single `sea_level` series for everything — rejected  
