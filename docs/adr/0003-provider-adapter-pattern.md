# ADR 0003 — Provider-adapter pattern

## Context

Upstream metocean sources use incompatible formats, datums, and licenses. The public API must remain provider-independent.

## Decision

Isolate all upstream I/O and native schemas behind **provider adapters** implementing domain ports. Route handlers must not call upstream APIs directly.

## Status

Accepted

## Consequences

- Vendor formats stay out of the domain layer  
- New sources can be added incrementally  
- Licensing checks can be enforced at adapter/config boundaries  

## Alternatives

- Direct upstream calls from routes — rejected  
- Generic “pass-through JSON” API — hides scientific differences  
