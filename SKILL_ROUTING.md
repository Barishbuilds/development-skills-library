# Route a task to a Skill

1. Establish the user outcome, actual stack and authorized scope.
2. Choose one primary Skill below, with one companion when it addresses a real adjacent risk.
3. Open its full [manifest entry](SKILLS_MANIFEST.json), read the complete `instruction` and relevant `resources`, and resolve any referenced framework details against the current project.
4. Apply the procedure to the actual surface or contract. Record the observed verification and what remains untested.

| Task | Start with | Additional evidence |
| --- | --- | --- |
| Typography and spacing on mobile | [Better Typography](skills/better-typography/SKILL.md) and [Better Layout](skills/better-layout/SKILL.md) | [Interface Evidence](skills/interface-evidence/SKILL.md) for native text scaling and reachable actions. |
| Remove generic AI-generated design patterns | [Interface Evidence](skills/interface-evidence/SKILL.md) | [Reference notes](docs/reference-notes.md) point to Unslop, Hallmark and Anti-AI-Slop. Treat their aesthetic suggestions as inputs to product-specific decisions. |
| Design native Flutter animation | [Interface Evidence](skills/interface-evidence/SKILL.md) | Review the [native animation guidance](https://docs.flutter.dev/ui/animations) and [UI checks](skills/interface-evidence/references/ui-checks.md). Web presets remain reference material. |
| Audit Firebase authentication and authorization | [Reliable API Review](skills/reliable-api-review/SKILL.md) | Search the manifest for Firebase Authentication and Firestore. Open the exact SDK and security rules companions. Use synthetic accounts and an authorized emulator for reviewed tests. |
| Handle API timeout, retries and duplicates | [Reliable API Review](skills/reliable-api-review/SKILL.md) | [Failure ledger](skills/reliable-api-review/references/failure-ledger.md), then [Data Consistency Review](skills/data-consistency-review/SKILL.md) for durable outcomes. |
| Review security and software supply-chain risks | [Skill Library Maintenance](skills/skill-library-maintenance/SKILL.md) for package changes | Check supplier pins and execution scope. The manifest links Trail of Bits material for scoped defensive review. |
| Discover and update agent Skills | [Skill Library Maintenance](skills/skill-library-maintenance/SKILL.md) | [Maintenance workflow](docs/maintenance.md) and public upstream proposals. |
| Evaluate a model or agent feature | [Agent Feature Review](skills/agent-feature-review/SKILL.md) | Use representative evaluation inputs and scoped tool permissions. |

See the [original routing guide](docs/routing.md) for further paths and the [public MCP guide](docs/mcp.md) for supported documentation and design lookups.
