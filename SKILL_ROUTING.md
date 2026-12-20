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
| Evaluate a model or agent feature | [Agent Feature Review](skills/agent-feature-review/SKILL.md) | Search the manifest for `astra-evals` (conditional Codex CLI replay/trigger eval reference) when testing rules or Skills. |
| Build or fix UI from a concept or mockup | [Astra UI](skills/astra-ui/SKILL.md) | Pair with [Better Layout](skills/better-layout/SKILL.md), [Better Typography](skills/better-typography/SKILL.md) or [Interface Evidence](skills/interface-evidence/SKILL.md) as needed. Verify desktop and mobile renders. |
| Build web animation, canvas or short video | [Astra Motion](skills/astra-motion/SKILL.md) | [Interface Evidence](skills/interface-evidence/SKILL.md) for accessibility and reduced motion. Web plugins noted inside are optional and Codex-specific. |
| Plan a large new feature, app or UI | [Astra Spec First](skills/astra-spec-first/SKILL.md) | Write a short spec and HTML mockup before code; use [Astra Task Brief](skills/astra-task-brief/SKILL.md) for smaller scoped tasks. |
| Write a clear brief before a complex task | [Astra Task Brief](skills/astra-task-brief/SKILL.md) | Skip for one-line fixes. Define Goal, Context, Constraints, Done when and a proof command. |
| Coordinate parallel multi-agent work | [Astra Subagents](skills/astra-subagents/SKILL.md) | Only when parallel work is requested and files split cleanly. Check your client's actual subagent and worktree support. |
| Refactor or migrate code safely | [Astra Refactor](skills/astra-refactor/SKILL.md) | One theme per pass with a before/after check; follow with [Astra Verify Done](skills/astra-verify-done/SKILL.md). |
| Review a PR or diff with project rules | [Astra Code Review](skills/astra-code-review/SKILL.md) | Add [Reliable API Review](skills/reliable-api-review/SKILL.md) for auth, retries and API boundaries. `/review` is Codex-specific. |
| Run a security review or write a threat model | [Astra Security](skills/astra-security/SKILL.md) | [Reliable API Review](skills/reliable-api-review/SKILL.md) for backend authority. `.env` deny profiles, `codex sandbox` and `execpolicy` are opt-in Codex features. |
| Verify a task before calling it done | [Astra Verify Done](skills/astra-verify-done/SKILL.md) | Run real proof commands, compare against Done when, review the diff and state what was not covered. |
| Maintain project continuity across chats | [Astra Wiki](skills/astra-wiki/SKILL.md) | Keep `docs/wiki/index.md`, `log.md` and topic pages; code and tests win if they disagree. |
| Trim old prompts or stop repeat mistakes | [Astra Tune Instructions](skills/astra-tune-instructions/SKILL.md) | For a single repeated mistake (twice), use [Astra Retro](skills/astra-retro/SKILL.md) to propose one concrete line with backup and diff. |

Small, clear tasks (quick fixes, single-file edits, simple questions) do not need extra Skills or subagents. Client-specific Astra references (`astra-persistent-mode`, `astra-overnight`, `astra-evals` as conditional; `astra-pick-effort` as reference-only) remain pinned upstream and are not bundled globally.

See the [original routing guide](docs/routing.md) for further paths and the [public MCP guide](docs/mcp.md) for supported documentation and design lookups.
