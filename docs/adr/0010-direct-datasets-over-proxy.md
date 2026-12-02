# ADR 0010 — Prefer direct datasets over pure API proxying

## Context

Many metocean “APIs” are convenient but rate-limited, non-commercial, or scientifically opaque. The project aims to build infrastructure that can work with underlying scientific datasets when licensing permits.

## Decision

Prefer **acquiring and processing underlying open datasets** (constituent NetCDF, station archives, CMEMS products) over solely proxying third-party HTTP APIs. HTTP adapters remain valid for prototyping and sources that are API-native (e.g. NOAA CO-OPS), subject to their terms.

## Status

Accepted

**Accepted by:** project owner (R2-A authorization, 2026-12-02)

## Consequences

- Emphasizes acquisition, lazy subsetting, and local/SEA storage  
- Reduces dependence on free SaaS NC terms (e.g. Open-Meteo free API) for core value  
- Increases responsibility for license compliance and storage discipline  

## Alternatives

- Pure multi-API gateway — rejected as primary strategy  
- Mirror all global grids locally — rejected under $0 and redundancy rules  
