# Changelog

## 0.2.0

Integrates reviewed workflows from `51bodila/101-percent-of-astra-6.3` (`9a169a78d07850f09da5a276dd472f3ea27cb02a`, MIT). Bundles 12 Skill packages verbatim with MIT notices and SHA-256 records (`astra-tune-instructions`, `astra-task-brief`, `astra-spec-first`, `astra-verify-done`, `astra-retro`, `astra-wiki`, `astra-subagents`, `astra-ui`, `astra-motion`, `astra-refactor`, `astra-code-review`, `astra-security`). Indexes 3 conditional Skills (`astra-persistent-mode`, `astra-overnight`, `astra-evals`) and 1 reference-only Skill (`astra-pick-effort`) in the upstream catalog without auto-applying upstream `AGENTS.md`, `config/astra.config.toml`, installers or plugins. Updates task routing, client docs and selective install groups (`planning`, `review`, `workflow`). Promoted to approved release status following hosted CI pass on Windows, Linux and macOS for commit `71af965c55c6f1120f0d9c2804ae5ed887ea7ec7` (run `50571362532`).

## 0.1.1 candidate

Adds task-to-Skill navigation, companion-aware JSON and CSV discovery, a master catalog, a version and provenance record, task search, and agent-facing entry points. The published v0.1.0 remains the approved release pending review of this candidate.

## 0.1.0

The initial public distribution contains original task routing, UI verification, API reliability, database consistency, agent evaluation and package upkeep guidance. It bundles four Better Interface-family Skills and Humbleteam Design Review from exact upstream commits with MIT notices. It also provides an upstream catalog, selective local installation, rollback, public metadata checks, licensing and integrity validation, and ChatGPT Project retrieval guidance.
