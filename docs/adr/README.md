# Architecture Decision Records

**Document type:** Process and index  
**Status vocabulary:** `Accepted` | `Proposed` | `Superseded` | `Rejected`

ADRs record significant technical decisions for Open Metocean API. They were reintroduced in the Phase 0.1 documentation pass because the committed tree previously embedded decisions only in design pages.

**Publication:** Repository-only. Under the Documentation Governance and Publication Policy in `AGENTS.md`, these ADRs are public in this repository but are excluded from the Zensical website build and navigation (owner decision, 2026-12-02). Exclusion from the website is a publication choice, not access control.

**Classification (per ADR, policy section 2):** Each ADR is classified individually in the index below. ADRs 0008, 0009, and 0012 contain a public technical decision alongside internal operating/commercial context; they are flagged `Review` so any private deliberation is separated before a future private migration. No ADR is privatized as part of a group.

## Template

Each ADR uses:

1. **Context**  
2. **Decision**  
3. **Status**  
4. **Consequences**  
5. **Alternatives**

Filenames: `NNNN-short-title.md` (four-digit number).

**Accepted** means the decision is binding for implementation (reflected in docs and/or code). **Proposed** awaits maintainer confirmation. **Superseded** means a later ADR replaces it.

As of owner decision 2026-12-14, ADRs 0001–0006 and 0008–0013 are **Accepted**; ADR 0007 is **Superseded** by ADR 0013.

## Index

| ADR | Title | Status | Classification |
|---|---|---|---|
| [0001](0001-modular-monolith.md) | Modular monolith | Accepted | Public — architecture |
| [0002](0002-python-fastapi.md) | Python and FastAPI | Accepted | Public — engineering standard |
| [0003](0003-provider-adapter-pattern.md) | Provider-adapter pattern | Accepted | Public — architecture / provider integration |
| [0004](0004-api-v1-namespace.md) | `/api/v1` namespace | Accepted | Public — API |
| [0005](0005-geographic-priority-indonesia-sea.md) | Indonesia/SEA geographic priority | Accepted | Public — scientific / geographic scope |
| [0006](0006-scientific-array-stack.md) | Xarray/NumPy; NetCDF/Zarr | Accepted | Public — scientific / processing |
| [0007](0007-postgresql-catalog.md) | PostgreSQL for catalog/metadata | Superseded by 0013 | Public — architecture / data (historical) |
| [0008](0008-zero-cost-constraint.md) | Strict $0 initial operating cost | Accepted | Public technical decision — Review private context before future migration |
| [0009](0009-domain-vs-billing-separation.md) | No billing in scientific domain | Accepted | Public technical decision — Review private context before future migration |
| [0010](0010-direct-datasets-over-proxy.md) | Prefer direct datasets where licensed | Accepted | Public — provider integration |
| [0011](0011-product-kind-honesty.md) | Product-kind honesty | Accepted | Public — scientific |
| [0012](0012-storage-processing-zero-cost.md) | Initial storage/processing for $0 | Accepted | Public technical decision — Review private context before future migration |
| [0013](0013-parquet-file-catalog.md) | Parquet/file-based catalog | Accepted | Public — architecture / data |

Owner R2-A authorization (2026-12-02) accepted ADRs 0006, 0007, 0010, and 0012. Owner decision 2026-12-14 accepted ADR 0013 (Parquet catalog), superseding ADR 0007. First integration sequence remains Track A (UHSLC observations) then Track B (EOT20).

Do not silently replace Accepted decisions. To revise one, write a new ADR that supersedes it and cite evidence.
