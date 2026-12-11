---
name: skill-library-maintenance
description: Maintain a curated Agent Skills collection with exact source pins, license review, integrity checks and explicit release approvals.
license: MIT
---

# Maintain a curated library

Read [the maintenance checklist](references/checklist.md). Compare upstream metadata with approved pins and stage only the exact relevant source. Read complete instructions, dependencies, executable behavior and file-level rights. Keep source references distinct from bundles that are approved and verified.

Use a clean destination for publication. Move only explicitly reviewed files into it. For each approved installed change, compare the canonical and active package tree, preserve the previous exact tree and run a narrow check in the intended client. Record approval and provenance separately from monitoring data.

Refresh manifests, notices, catalogs and changelog from the reviewed files. Run validation, review the staged Git tree and history, and obtain explicit authorization for the exact public release.
