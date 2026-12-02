# AGENTS.md — Open Metocean API

Instructions for coding agents and AI-assisted contributors. Humans remain accountable for all submitted work. See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

## Project identity

- Metocean data API project with a provider-independent public contract
- Initial domain focus: tides and sea level; Indonesia-interested, globally extensible
- Scientific integrity: provenance, units, vertical references, explicit limitations
- Modular monolith design; keep provider formats inside adapters
- Do not mix billing/subscription concerns into scientific domain logic

## Documentation hierarchy

If instructions conflict, **stop and report the conflict**.

1. Explicit maintainer/owner decisions for this repository
2. Public technical documentation under `docs/`
3. This `AGENTS.md`
4. Optional tool-specific rules
5. The current task prompt

## Essential reading

| Topic | Path |
|---|---|
| Docs home | `docs/index.md` |
| Architecture | `docs/architecture/overview.md`, `docs/architecture/storage-and-processing.md` |
| Scientific model | `docs/data/scientific-data-model.md` |
| Providers / inventory | `docs/data/provider-catalog.md`, `docs/data/source-inventory.md` |
| Licensing | `docs/data/licensing-and-redistribution.md` |
| ADRs | `docs/adr/README.md` |
| API proposals | `docs/api/overview.md`, `docs/api/conventions.md` |
| Roadmap | `docs/project/implementation-roadmap.md` |
| Contributing | `CONTRIBUTING.md` |
| Security | `SECURITY.md` |

## Engineering principles

- Do not invent requirements, endpoints, integrations, test results, or licenses
- Distinguish design proposals from implemented behavior
- Prefer small, testable, documented changes
- Preserve provenance and attribution
- Verify provider claims against primary sources (URL + access date)
- Do not introduce paid services or secrets without explicit authorization

## Before changing the repository

1. Inspect the current tree
2. Read the relevant public docs
3. Confirm whether application code exists yet (it may not)
4. Ask when requirements are ambiguous

## Must not

- Claim software capabilities that are not in the repository
- Claim tests passed without running them
- Claim licensing was verified without evidence
- Deploy, publish, merge, or incur costs without authorization
- Represent AI as a human author or reviewer

## Skills

Reusable workflows: [`.agents/skills/`](.agents/skills/)

- `documentation-review`
- `provider-research`
- `scientific-data-review`
