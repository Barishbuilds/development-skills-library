# Development Skills Library

Curated Agent Skills for developers who want practical guidance on one task without installing an entire collection. This library distributes **11 complete installable packages** and indexes **299 upstream entries across 34 repositories**. Five upstream packages are bundled alongside six original packages. Each bundled Skill includes its instruction files, companions and license evidence. Upstream entries retain exact source pins and their own usage boundaries.

[Browse the catalog](MASTER_SKILLS_CATALOG.md) · [Machine-readable manifest](SKILLS_MANIFEST.json) · [Task routing](SKILL_ROUTING.md) · [ChatGPT Projects](NOW_PROJECT_SKILL_ROUTER.md)

## Contents

- [Quick start](#quick-start)
- [What is included](#what-is-included)
- [Clients and ChatGPT](#clients-and-chatgpt)
- [Route a real task](#route-a-real-task)
- [Research and verification](#research-and-verification)
- [Maintenance, security and contributions](#maintenance-security-and-contributions)
- [Repository map](#repository-map)
- [Compatibility and roadmap](#compatibility-and-roadmap)

## Quick start

From the root of a trusted release checkout, use Python 3.10 or newer. The installer uses the standard library and copies only selected packages.

```sh
python -B tools/library.py list typography
python -B tools/library.py inspect better-typography
python -B tools/library.py install better-typography --client codex --dry-run
python -B tools/library.py install better-typography --client codex
```

Use `groups` to browse small task groups. Stage a reviewed group into a separate directory with `python -B tools/library.py stage --group backend --dest ../skills-inspection`. Verify an installation against package hashes with `verify`. Replacing an existing tree requires an explicit digest and creates a rollback copy. [Install and restore](docs/agents.md)

## What is included

| Bundled Skill | Best used for |
| --- | --- |
| [Better Layout](skills/better-layout/SKILL.md) | Spacing, responsive grouping, alignment and hierarchy |
| [Better Typography](skills/better-typography/SKILL.md) | Type scale, font support, wrapping and readability |
| [Better Colors](skills/better-colors/SKILL.md) | Semantic color roles, contrast and theme variants |
| [Better Writing](skills/better-writing/SKILL.md) | Interface copy, errors and recovery actions |
| [Design Review](skills/design-review/SKILL.md) | Evidence-led review of interface states and responsive behavior |
| [Development Routing](skills/development-routing/SKILL.md) | Selecting relevant guidance and verifying the resulting decision |
| [Interface Evidence](skills/interface-evidence/SKILL.md) | Visual hierarchy, accessibility, interaction and motion |
| [Reliable API Review](skills/reliable-api-review/SKILL.md) | Authorization, timeouts, retries and duplicate requests |
| [Data Consistency Review](skills/data-consistency-review/SKILL.md) | Durable state, revisions, migrations and synchronization |
| [Agent Feature Review](skills/agent-feature-review/SKILL.md) | Tool authority, evaluation and failure recovery |
| [Skill Library Maintenance](skills/skill-library-maintenance/SKILL.md) | Upstream monitoring, provenance and approved releases |

**Active** entries are distributed and installable. **Reference-only** entries point to pinned upstream material. **Conditional** entries require dependency, account or runtime checks. **Staged** entries need more review. **Rejected** entries are excluded from selective installation. [Searchable JSON](SKILLS_MANIFEST.json) · [CSV](SKILLS_MANIFEST.csv)

## Clients and ChatGPT

Codex, Claude Code and Cursor use client-specific discovery directories. The installer supports these paths plus an explicit destination for other Agent Skills clients. A chat assistant can also read instructions and companion files directly using the [Project router](NOW_PROJECT_SKILL_ROUTER.md). That text-based route works with whatever browsing or file access the session actually has. It does not confer local executable or MCP access. [Client guide](docs/agents.md)

## Route a real task

1. Select the user outcome and actual stack before choosing a Skill.
2. Locate one primary Skill and a relevant companion through [task routing](SKILL_ROUTING.md) or `python -B tools/library.py list "API retries and timeouts"`.
3. Read the full instruction and the companion files listed under `resources` in the [manifest](SKILLS_MANIFEST.json). Reconcile guidance with the project's rules and observed behavior.
4. Make the decision concrete and report the smallest check that establishes what worked.

| Example | Apply it to the work |
| --- | --- |
| Frontend design | Use the typography and layout references to fix grouping and readable type before adding motion. Verify at narrow widths and with localized text. |
| Native Flutter | Use interaction and accessibility checks to verify focus, scaling and animation interruption. Consult Flutter-specific guidance before carrying over a web preset. |
| Backend and API | Define what happens when a request times out after a write. Verify the operation receipt, deduplication and the user's visible recovery state. |
| Defensive security | Identify which identity has authority under the backend contract. Test denied requests with synthetic accounts and review upstream dependencies before enabling them. |
| Agent feature | Define tool scope and verifiable outcomes, then exercise representative scenarios and predictable fallback behavior. |

## Research and verification

Use [design websites](docs/websites.md) for exact interaction references, and [public MCP documentation](docs/mcp.md) for verified lookup capabilities. Start with the provider's actual permissions and keep private source out of research prompts. For a user-facing change, verify behavior in the actual browser, device or allowed synthetic environment. The [reference notes](docs/reference-notes.md) distinguish evidence from a recommendation.

## Maintenance, security and contributions

The public checker monitors pinned upstream repositories and reports observed changes for review. The release workflow requires a separate license, dependency and content review, a verified package tree, rollback evidence and approval for publication. GitHub Actions validates the reviewed manifest and runs the installer's test suite with read-only permissions. [Maintenance](docs/maintenance.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

Original tooling and guidance use the [MIT license](LICENSE). Retain the original notices for bundled third-party material. [Third-party notices](THIRD_PARTY_NOTICES.md) · [Per-file licenses and hashes](catalog/license-manifest.json)

## Repository map

| Path | Purpose |
| --- | --- |
| [skills/](skills) | Distributed instruction files, companions and license texts |
| [catalog/](catalog) | Pins, reviewed file lists and the searchable source index |
| [docs/](docs) | Client setup, research references, testable workflows and maintenance |
| [tools/](tools) and [tests/](tests) | Installer, updater, validation and focused tests |
| [AGENTS.md](AGENTS.md) and [llms.txt](llms.txt) | Agent-facing navigation. Clients may ignore the `llms.txt` convention. |
| [LIBRARY_VERSION.json](LIBRARY_VERSION.json) | Approved release, verification evidence and checkout provenance |

## Compatibility and roadmap

The published **v0.1.0** package and installer checks passed in hosted CI on Windows, Linux and macOS. Native discovery was exercised in an isolated Windows Codex session. Claude Code and Cursor discovery remain unverified. The linked run covers the approved release. [v0.1.0 CI run](https://github.com/Barishbuilds/development-skills-library/actions/runs/48738170444)

Future work includes checking discovery in more clients, adding carefully reviewed companion links, and expanding the release only after provenance and license review. See the [changelog](CHANGELOG.md) for what is already included.
