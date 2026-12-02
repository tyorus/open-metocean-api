# ADR 0009 — Domain vs billing separation

## Context

Commercial hosting or future integrations must not capture the open scientific core. Billing concerns corrupt domain models if mixed in.

## Decision

Keep **authentication, entitlements, and billing** out of scientific domain types and provider adapters. Any future access-control gateway sits at the edge.

## Status

Accepted

## Consequences

- OSS self-host remains useful without Monsun or any commercial host  
- Domain reviews can ignore subscription logic  
- Commercial products may compose the OSS engine without forking domain semantics  

## Alternatives

- Embed plan limits in domain services — rejected  
