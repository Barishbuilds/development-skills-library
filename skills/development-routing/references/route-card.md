# Route card

| Task | Evidence that should guide the choice | Useful adjacent discipline |
| --- | --- | --- |
| UI/UX, typography, spacing or visual polish | Actual screen, tokens, long content and user action | Contrast, keyboard focus, responsive structure |
| Motion and accessibility | Trigger, interruption, input method and reduced-motion behavior | Native accessibility semantics and focus order |
| Flutter UI | Constraints, text scaling, theme and widget or device evidence | Native tests and form semantics |
| Architecture or database | Ownership, read/write boundaries and normal execution path | Migration, compatibility, rollback |
| Authentication, authorization and APIs | Trust boundary, actor, object and contract | Lost response, retry budget, telemetry |
| Synchronization and reliability | Durable state, revisions, duplicate events and recovery | Fault-injection tests and acknowledgment |
| AI/ML and agent features | Representative inputs, allowed actions, output quality and cost | Evaluation, privacy, fallback and approval |
| Security review | Data exposure and changed trust boundaries | Defensive mitigations and regression checks |

For each finding, keep one observation, one consequence, and one check. If a browser, device or dependency is absent, record which evidence was available.
