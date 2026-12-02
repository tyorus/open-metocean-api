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

## Documentation Governance and Publication Policy (canonical)

This section is the canonical, tool-independent record of the owner-provided
Documentation Governance and Publication Policy (mandatory from 2026-12-02).
It applies to all future phases, all documentation creation and edits,
navigation changes, and publication workflows, for all agents, maintainers,
and contributors. Tool-specific rules and skills (hierarchy levels 4-5) must
reference this section and must not duplicate or override it.

Conflict resolution (explicit): hierarchy level 2 above means documentation
**classified as public** under this policy. Do **not** assume every file
under `docs/` is public. Where any other repository instruction implies
automatic publication of a document, this policy and explicit owner
decisions prevail; when classification is ambiguous, stop and ask the owner.

### 1. Documentation classification

Classify every documentation file by intended audience before creating or
modifying it.

- **Public documentation** belongs in the public repository and may be
  published through Zensical when appropriate: architecture and system
  design; API specifications and references; data sources, licensing, and
  provenance; scientific methodology and data models; reproducible
  processing and acquisition methods; getting-started documentation;
  reusable contributor and development guides; public technical and
  scientific ADRs. It must provide genuine value to users, researchers, or
  contributors.
- **Private project documentation** must not be committed to the public
  repository or published through Zensical: phase completion reports; owner
  review reports and acceptance records; internal decision-gate reports;
  detailed implementation roadmaps and execution plans; internal
  operational status and troubleshooting notes; private maintainer
  deliberations; personal or commercial strategy documents. Store these in
  an approved private repository or private documentation location. Hiding
  a file from Zensical navigation does **not** make it private.

### 2. ADR classification

Classify ADRs individually; never publish or privatize all ADRs as a group.
Keep public: architecture, API and data-model, scientific and processing,
provider integration decisions, and public engineering standards. Keep
private: personal or internal strategy deliberations, private commercial
planning, and internal billing/financial deliberations where publication is
not appropriate. If an ADR mixes public technical decisions with private
deliberations, separate them: preserve the reusable technical decision as a
public ADR and move private context to private documentation.

### 3. Development documentation

Reusable technical documentation is public by default when it supports
reproducibility, transparency, or external contribution (testing
instructions, provider integration guides, scientific acquisition
procedures, development environment setup, contribution guidelines). Keep
machine-specific instructions, private credentials guidance, and internal
maintainer procedures out of public documentation. Advanced contributor
documentation may remain in the public repository without appearing in the
main website navigation.

### 4. Zensical publication policy

Zensical navigation is a publication decision, not an access-control
mechanism. Before adding documentation to the navigation: (1) confirm its
intended audience; (2) confirm it is approved for public disclosure;
(3) check it contains no internal project-management information;
(4) verify all referenced documents are also public. Private documents must
never be included in the public documentation build or navigation. Do not
hide public technical documentation merely because it is advanced or
intended for contributors.

### 5. Private document handling

Before creating, moving, or removing private project documentation: use an
approved private storage location; preserve version history where
possible; verify backups before removing files from the public repository;
never rely solely on an untracked local working copy as the only backup;
use narrowly scoped `.gitignore` rules; do not introduce broad ignore
patterns that could hide public documentation. If no verified private
storage or backup location is available, stop and request owner direction
before removing existing tracked documents.

### 6. Git and publication safety

Removing a document from the current public repository does not erase its
previous Git history. Unless explicitly authorized by the owner: do not
rewrite Git history; do not force-push; do not amend or reset published
commits; do not publish private documents; do not commit or push
documentation separation changes without owner approval. If actual
credentials or secrets are discovered in public history, stop and report
the finding separately; do not independently rewrite history.

### 7. Reference and build integrity

Whenever documentation is moved, privatized, or removed, audit: Zensical
navigation and configuration; internal documentation links; README
references; CI and documentation build workflows; contributor
instructions; scripts and automation referencing affected files. Replace
references to private documents with suitable public technical explanations
when needed. Public documentation must build without broken references.

### 8. Mandatory agent behavior

Before creating or modifying documentation, determine whether the content
is public or private. Agents must not: publish phase reports or
owner-review documents by default; add internal roadmaps to public
navigation without owner approval; assume every file under `docs/` is
public; assume excluding a file from Zensical makes it private; move or
delete existing documentation without checking its classification and
backup requirements. When classification is ambiguous, stop and ask the
owner before publishing.

## Essential reading

| Topic | Path |
|---|---|
| Docs home | `docs/index.md` |
| Architecture | `docs/architecture/overview.md`, `docs/architecture/storage-and-processing.md` |
| Scientific model | `docs/data/scientific-data-model.md` |
| Providers / inventory | `docs/data/provider-catalog.md`, `docs/data/source-inventory.md` |
| Licensing | `docs/data/licensing-and-redistribution.md` |
| ADRs (public technical/scientific only; classify per ADR) | `docs/adr/README.md` |
| API proposals | `docs/api/overview.md`, `docs/api/conventions.md` |
| Roadmap | `docs/project/implementation-roadmap.md` (private maintainer document under the policy above; not public technical documentation) |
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
5. Before creating or modifying any documentation, classify it as public or
   private under the Documentation Governance and Publication Policy above;
   confirm audience and public-disclosure approval before touching Zensical
   navigation or publication workflows

## Must not

- Claim software capabilities that are not in the repository
- Claim tests passed without running them
- Claim licensing was verified without evidence
- Deploy, publish, merge, or incur costs without authorization
- Represent AI as a human author or reviewer
- Publish private project documentation (phase reports, owner reviews,
  decision gates, internal roadmaps) or treat Zensical exclusion as privacy
- Move, delete, or privatize documentation without classification and
  verified private backup, or rewrite Git history / force-push without
  explicit owner authorization

## Skills

Reusable workflows: [`.agents/skills/`](.agents/skills/)

- `documentation-review`
- `provider-research`
- `scientific-data-review`
