---
name: interface-evidence
description: Review hierarchy, responsive layout, accessibility and motion from actual interface evidence in web or native mobile products.
license: MIT
---

# Interface evidence

Read [the UI verification matrix](references/ui-checks.md) and the existing design system. Start with the primary job of the screen and its current state. Identify the control the user must find, the message they need to understand and what can go wrong.

- Inspect the same surface at its supported sizes, appearances and text scales. Report which rendering exposes any clipping, misalignment or buried action. If a narrow view cannot fit the interaction, change composition before shrinking type.
- Separate the product's visual character from its state cues. Use semantic type and color roles. Check the rendered foreground against its actual background. Text, shape, or accessible semantics should convey meaning when color is ambiguous.
- Give motion one job, such as retaining orientation or confirming a state change. Specify interruption, repeated input and reduced-motion behavior.
- On the web inspect responsive reflow, tab order, focus restoration and visible link or button semantics. In Flutter inspect widget constraints, text scaling, semantics and native interactions. A screenshot establishes appearance, while keyboard or screen-reader behavior needs a direct check.

Use public component examples to study the interaction or layout. Preserve the project's stack and identify which decision the reference changed.
