# Contributing

Thank you for contributing to Open Metocean API.

You do **not** need Cursor, a paid AI subscription, or any particular AI vendor.

## Principles

- Scientific accuracy and reproducibility
- Clear documentation
- Small, reviewable changes
- Respect for upstream licensing and attribution
- Honest testing (do not claim tests passed without running them)

## Ways to help

- Documentation fixes and clarifications
- Provider research with primary sources
- Bug reports (against docs today; against code when it exists)
- Future: adapters, scientific algorithms, tests, performance, security reports

Discuss substantial features in an issue before large implementations (once hosting is available).

## Workflow

1. Read the [README](README.md) and [docs/index.md](docs/index.md)
2. Check existing issues/PRs when a host exists
3. Use a focused branch
4. Make the change; update docs
5. Add or update tests when application code exists
6. Open a pull request with clear reasoning
7. Respond to review

## Pull requests should explain

- Problem and proposed change
- Technical reasoning
- Testing performed (or “docs only”)
- Documentation updates
- Scientific references where applicable
- Provider and licensing implications
- Material AI assistance (see below)

## Scientific and provider contributions

Include:

- Original data source and version
- Coverage, resolution, units, coordinates
- Vertical reference (or explicit unknown)
- License / redistribution conditions (primary URLs + access dates)
- Attribution requirements
- Validation method and known limitations

Do not invent provider APIs or permissions. Label synthetic fixtures as synthetic.

## AI assistance disclosure

Minor autocomplete does not require disclosure.

Material AI assistance (generated functions, tests, substantial docs, architecture drafts) should be disclosed in the PR:

```text
AI assistance:
- Tool/model: [name and version, if known]
- Purpose: [what AI assisted with]
- Scope: [files, code, tests, or documentation]
- Human verification: [what the contributor reviewed and tested]
- Limitations: [known unverified areas]
```

Humans remain responsible for submitted work. AI tools are not authors or reviewers. Verify citations, licenses, and scientific claims against primary sources. Do not paste secrets, credentials, or restricted datasets into external AI tools.

## Code quality (when code exists)

Planned tools: Ruff, Pyright, Pytest. Exact commands will be documented with the application package. See [docs/development/testing.md](docs/development/testing.md) and [provider development](docs/development/provider-development.md).

## Licensing

- Project source code is **AGPL-3.0-or-later** (see [LICENSE](LICENSE))
- Do not relicense upstream data under the project license by assumption
- Submit only work you have the right to contribute
- Identify third-party content, datasets, and copied text in PRs
- No CLA/DCO is required unless maintainers adopt one later

## Security

See [SECURITY.md](SECURITY.md). Do not publish exploit details before maintainers can respond.

## Agents

Coding agents should follow [AGENTS.md](AGENTS.md). Optional skills: [`.agents/skills/`](.agents/skills/).

Before creating or modifying documentation, classify it as public or private under the Documentation Governance and Publication Policy in [AGENTS.md](AGENTS.md). Private project documents (phase reports, owner reviews, internal roadmaps) must not be committed here or published through the documentation site; excluding a file from the site does not make it private.
