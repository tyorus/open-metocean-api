# ADR 0008 — Strict $0 initial operating cost

## Context

Early phases must not create financial exposure. AGENTS.md forbids incurring costs without authorization.

## Decision

Initial operating cost is strictly **$0**: no paid APIs, paid infrastructure, PAYG services, trials that require payment instruments, or services that may incur charges. Prefer local disk, free upstream open data, and existing free CI/docs hosting.

## Status

Accepted

## Consequences

- Blocks Open-Meteo paid customer API, TPXO commercial licenses, paid clouds unless explicitly authorized later  
- Favors SEA subsets and on-demand compute  
- Free registration accounts (CMEMS, AVISO, Earthdata) are allowed if they remain free of charge  

## Alternatives

- Freemium cloud with card on file — rejected for initial phases  
- Sponsored paid credits — requires explicit maintainer authorization  
