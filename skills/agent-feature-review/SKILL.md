---
name: agent-feature-review
description: Review AI and agent features using representative evaluations, explicit tool authority, privacy boundaries and predictable fallbacks.
license: MIT
---

# Agent feature review

Read [the evaluation record](references/evaluation-record.md). Define the task and measurable acceptance outcome before selecting a model or a tool. Mark which inputs can contain untrusted text. Identify what the agent may read and which actions require separate permission.

Use tools narrowly and show the user a dependable way to recover when context is missing or the service fails. Keep private data out of research requests and telemetry. For tools with side effects, test authorization and review boundaries with mocks and synthetic inputs. Report verification as an observed result on the tested tasks.

Compare the same examples against a stable baseline. Include ambiguity, interrupted work and unknown tool outcomes. Track an actionable error taxonomy, latency, cost and manual recovery where they affect product decisions.
