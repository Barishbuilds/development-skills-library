# Development Skills Library

A curated collection of Agent Skills for UI, engineering, and review. Start with a task, find a targeted Skill, and read its complete instructions and companions before applying it.

[Browse the catalog](catalog/CATALOG.md) · [Choose a Skill for a task](docs/routing.md) · [Install by client](docs/agents.md) · [Use in ChatGPT Projects](NOW_PROJECT_SKILL_ROUTER.md)

## Quick start

From the root of a trusted release checkout, use Python 3.10 or newer. The installer uses the standard library and copies only selected packages.

```sh
python -B tools/library.py list typography
python -B tools/library.py inspect better-typography
python -B tools/library.py install better-typography --client codex --dry-run
python -B tools/library.py install better-typography --client codex
```

Use `groups` to browse small task groups, `stage` to copy reviewed material to a separate inspection directory, and `verify` to compare an installation against package hashes. Explicitly replacing an existing tree requires its full digest and creates a rollback copy. [Install and restore](docs/agents.md)

## How to read the catalog

This release distributes **11 installable Skill packages**. The catalog indexes **299 upstream entries** across 34 repositories. Five of those upstream entries are bundled alongside six original packages.

**Active** means bundled and eligible for local installation. Each bundle has a reviewed package hash and complete published license record. **Reference-only** links to an upstream source for research. **Conditional** points to material with dependency, account or runtime prerequisites. **Staged** identifies candidates with additional review pending. **Rejected** records entries excluded from selective installation. The pinned source index is broader than the installable set.

The publication checks package bytes, metadata, local references, licensing records and installer behavior. A packaged Skill's effectiveness depends on the task, agent, evidence and permissions. [Searchable JSON](catalog/skills.json) · [CSV](catalog/skills.csv)

Installer tests and isolated Codex discovery ran on Windows. Linux and macOS are configured in CI and await a hosted run. Claude Code and Cursor setup is documented, with client discovery still unverified.

## Stewardship

The public repository tracks upstream metadata for review. It distributes only packages explicitly listed in the reviewed manifest. GitHub Actions runs local-copy, metadata and integrity checks with read permission. [Maintenance](docs/maintenance.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

Original tooling and author-written guidance use the [MIT license](LICENSE). [Third-party notices](THIRD_PARTY_NOTICES.md) and the [per-file licensing manifest](catalog/license-manifest.json) describe bundled upstream material. For external guidance, verify the upstream terms.
