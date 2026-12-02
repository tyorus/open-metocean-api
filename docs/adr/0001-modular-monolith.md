# ADR 0001 — Modular monolith

## Context

The project needs clear boundaries for API, domain, and providers without premature distributed-systems complexity.

## Decision

Build a **single deployable modular monolith** with inward-facing dependencies toward the domain. Defer microservices until independent scaling or team boundaries are demonstrated.

## Status

Accepted

## Consequences

- Simpler local development and $0 operations  
- Package boundaries must be enforced by convention and review  
- Extraction to services remains possible later via ports  

## Alternatives

- Microservices from day one — rejected as premature  
- Monorepo of many deployables — unnecessary operational cost  
