# Failure ledger

| Situation | Contract to verify |
| --- | --- |
| Validation or authorization failure | No durable mutation and clear recovery or escalation |
| Rate limit or temporary load | Bounded retry and user feedback when the budget ends |
| Response lost after mutation | The operation receipt resolves the outcome |
| Duplicate or concurrent delivery | One effect for one intent |
| Changed intent with the same key | Conflict without altering the original result |
| Identity change while waiting | Old result cannot update the current view |

Use synthetic transport and separate business state, HTTP outcome and local UI state in assertions. Never use private records as fixtures.
