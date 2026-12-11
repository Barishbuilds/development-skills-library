# Select Skills by task

Read the actual task and project instructions. Identify the normal entry point, the behavior the user expects and the most likely failure that crosses a discipline. Select one primary Skill and add only the supporting knowledge that changes the decision. Read the complete instructions and each relevant companion. Validate external advice against the platform, the project's contract and current evidence.

| Task | Start with | Apply and verify |
| --- | --- | --- |
| Visual craft, typography, spacing and copy | [Interface Evidence](../skills/interface-evidence/SKILL.md) plus [Better Typography](../skills/better-typography/SKILL.md), [Better Layout](../skills/better-layout/SKILL.md), [Better Colors](../skills/better-colors/SKILL.md) or [Better Writing](../skills/better-writing/SKILL.md) | Measure hierarchy, alignment and contrast. Preserve meaningful brand choices and test difficult content. |
| UX review, accessibility or motion | [Design Review](../skills/design-review/SKILL.md) and its [rubric](../skills/design-review/references/review-rubric.md) | Verify task reachability, focus and semantics. Check interrupted and reduced motion in the actual interface. |
| Flutter and native mobile | [Interface Evidence](../skills/interface-evidence/SKILL.md) and [Flutter's adaptive guidance](https://docs.flutter.dev/ui/adaptive-responsive) | Work with widget constraints, text scaling and accessible semantics. Verify in the relevant widget/browser/device environment. |
| Architecture, database and synchronization | [Data Consistency Review](../skills/data-consistency-review/SKILL.md) | Identify the authority, durable states and migration cases. Verify restart, delete delivery and conflicts. |
| Authentication, authorization, APIs and request handling | [Reliable API Review](../skills/reliable-api-review/SKILL.md) | Test denied access with synthetic accounts. Bound retries and recover from uncertain mutations using the exact receipt. |
| QA, reliability or security | [Reliable API Review](../skills/reliable-api-review/SKILL.md) or [Data Consistency Review](../skills/data-consistency-review/SKILL.md) | Verify actual affected entry points and scoped defensive behavior. Use the [catalog](../catalog/CATALOG.md) for further stack guidance. |
| AI, ML and agent functionality | [Agent Feature Review](../skills/agent-feature-review/SKILL.md) | Evaluate representative outcomes, tool permissions, costs and predictable recovery with synthetic cases. |
| Curating and updating Skills | [Skill Library Maintenance](../skills/skill-library-maintenance/SKILL.md) | Compare exact pins, preserve complete package trees, review rights and get approval before release. |

For example, a small mobile chart with seven cramped targets can expose every daily value through an accessible list. Check text scale and focus rather than applying CSS recipes to Flutter. For a client that times out after sending a change, verify the mutation receipt before giving the user terminal feedback or repeating the write. [Reference guidance](reference-notes.md)

When external evidence changes a decision, consult the exact [design example](websites.md) or verified [documentation or design MCP](mcp.md). Record the applied principle and evidence, distinguish static review from runtime verification, and note what remains unverified.
