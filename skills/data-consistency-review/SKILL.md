---
name: data-consistency-review
description: Evaluate database changes, offline persistence, synchronization and migrations through explicit durable state and recovery cases.
license: MIT
---

# Data consistency review

Read [the recovery cases](references/recovery-cases.md). Identify the authoritative store, writer, transaction boundary, level of isolation, and the durable state each client can see. Choose which invariants hold across restart and replay.

Keep dirty local work, staged work, committed results and acknowledged state distinguishable. Define how versions and deletes travel through replication. For conflicts, document the authority, what merges, and what remains unconfirmed. Use representative synthetic historical records for migration. Prepare an explicit rollback or forward repair before applying it in an approved environment.

Check the normal entry point and fault boundaries. Demonstrate one invariant at a time with the smallest fixture that can distinguish a real regression.
