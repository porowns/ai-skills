---
id: coding/design/run-a-premortem
title: Before risky work, imagine it has failed
domain: coding
origin: source
sources: [klein-project-premortem]
enforce: skill
skills: [coding-designing-systems]
hooks: []
updated: 2026-11-28
---

**Rule:** Before starting risky work, assume it has already failed and list the most plausible reasons, then add a mitigation or a warning sign for the top ones.

**Why:** Asking "what could go wrong?" invites optimism. Assuming the failure has happened makes it easier to come up with concrete causes, and it gives people permission to raise doubts they would otherwise keep quiet.

**When not:** Small, easily reversed changes. The exercise costs time, so keep it for work that is expensive to undo.

**Example:**

```
"It's three months later and the payment migration failed. Why?"
- Old and new systems disagreed on rounding -> parallel-run and compare totals first.
- Retries double-charged customers -> require idempotency keys before cutover.
```

**Notes:** Source: klein-project-premortem: the method.
