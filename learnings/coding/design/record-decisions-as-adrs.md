---
id: coding/design/record-decisions-as-adrs
title: Record significant decisions as short decision records
domain: coding
origin: source
sources: [nygard-documenting-architecture-decisions]
enforce: skill
skills: [coding-designing-systems]
hooks: []
updated: 2026-11-28
---

**Rule:** Write each significant architecture decision as a short numbered record with its context, the decision, its status and its consequences, and supersede it instead of editing it when the decision changes.

**Why:** Later readers can see what was decided but not why, so they either follow a decision blindly or reverse it blindly. A short record kept next to the code preserves the reasoning, and superseding keeps the history visible.

**When not:** Reversible, local choices (a variable name, a private helper) don't need a record. Write one when the choice is costly to undo or affects other teams.

**Example:**

```
ADR 7: Store money as integer cents
Status: Accepted (supersedes ADR 3)
Context: Float rounding produced one-cent mismatches in invoices.
Decision: We will store all amounts as integer cents.
Consequences: Display code must format; old rows need a migration.
```

**Notes:** Source: nygard-documenting-architecture-decisions: whole post.
