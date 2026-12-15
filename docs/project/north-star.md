# North star

**Document type:** Public project goal  
**Audience:** Users, contributors, maintainers

## Goal

Build a **provider-independent metocean API** that gives developers consistent access to tides and sea-level data without erasing scientific context.

Success means:

- One stable API shape across heterogeneous upstream sources
- Canonical variables, SI units, UTC times, and explicit vertical references
- Provenance and attribution on every series
- Honest product kinds and limitations (no silent mixing of observations and predictions; no invented chart datum; not for navigation or legal use unless an upstream source explicitly supports that)
- Geographic priority for Indonesia and Southeast Asia without hard-coding a single region forever
- Local-first, **$0** operating path for development and early serving (file-backed scientific data + Parquet catalog)

## Where we are

Implemented locally today:

- UHSLC Research Quality observations for a curated SEA allow-list
- EOT20 harmonic tide predictions from a local constituent subset
- Parquet observation store + Parquet catalog (datasets, stations, ingest runs)
- FastAPI `/api/v1` health, stations, nearest-station, observations, predictions, and constituents endpoints
- Fixture-based tests and CI

License-cleared but not yet coded: NOAA CO-OPS adapter (U.S. reference).  
Not claimed as available until implemented and license-cleared: GOT/FES/TPXO ingest, national agency feeds, cloud deployment, authentication, or billing.

## Owner authorization (2026-12-15)

Phased implementation roadmaps (R1–R8) are **retired**. The owner authorizes continuing technical work on remaining gaps **without** waiting for per-phase roadmap gates.

Constraints that still bind:

- **Licensing fail-closed:** do not ingest or redistribute sources that remain UNVERIFIED or uncleared for the intended use (including GOT/FES/TPXO and Indonesian national products until written clearance exists)
- **ADR $0 / domain separation:** no paid cloud or billing-in-domain work without explicit cost authorization; keep scientific domain free of subscription logic
- **Scientific honesty:** product kinds, datums, and warnings stay visible

## Related

- [Architecture overview](../architecture/overview.md)
- [Licensing and redistribution](../data/licensing-and-redistribution.md)
- [Getting started](../getting-started/overview.md)
