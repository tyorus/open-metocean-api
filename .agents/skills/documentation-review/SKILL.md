---
name: documentation-review
description: >-
  Reviews Open Metocean API public documentation for consistency, technical
  accuracy, broken links, unsupported capability claims, and licensing honesty.
  Use when auditing docs/, README, CONTRIBUTING, SECURITY, or AGENTS.md.
---

# Documentation review

## When to use

- Public documentation PRs
- README / navigation checks
- Pre-release documentation audits

## Workflow

1. List documents in scope.
2. Verify internal links resolve.
3. Check that design proposals are labeled as proposals, not implemented features.
4. Flag contradictions across architecture, data model, API, and provider catalog.
5. Flag unsupported provider, license, or scientific claims.
6. Flag leakage of internal project-management language (phase gates, owner acceptance, private business strategy) in public files.
7. Report `PASS` / `PASS WITH NON-BLOCKING NOTES` / `FAIL` / `BLOCKED` with findings.

## Rules

- Prefer repository evidence over memory.
- Do not invent missing research.
- Do not authorize releases or implementation work.
