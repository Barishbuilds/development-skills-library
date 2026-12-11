---
name: reliable-api-review
description: Review API contracts, authorization, cancellation, retries and lost acknowledgments using defensive synthetic tests.
license: MIT
---

# Reliable API review

Read [the failure ledger](references/failure-ledger.md) and trace a normal request from input through durable outcome and client acknowledgment.

1. Identify the server-verified actor, the protected object and the policy applied on every request. Validate and bound inputs. Use authorized synthetic accounts when checking denied paths.
2. Identify what a timeout means before send, during handling and after commit. Avoid promising failure or success when the outcome is unknown.
3. For a retried mutation, scope its operation identity to actor, object and intended change. Atomically store the result with the mutation. A repeated identical operation returns that result, while a reused identity for a different intent yields a conflict.
4. Keep retries inside an end-to-end deadline. Honor retry guidance and the protocol contract. Cancellation stops waiting and requires a later receipt check when commit is uncertain.
5. Verify the client preserves pending work across restart and rejects stale results from a changed account. Record sanitized phases and error categories.
