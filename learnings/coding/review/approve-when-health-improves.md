---
id: coding/review/approve-when-health-improves
title: Approve a change once it improves code health
domain: coding
origin: source
sources: [google-eng-practices-review]
enforce: skill
skills: [coding-reviewing-code]
hooks: []
updated: 2026-11-28
---

**Rule:** Approve a change once it clearly improves the overall health of the code, even if it isn't how you'd have written it.

**Why:** There is no perfect code, only better code. Holding a change for days to reach perfection costs more than it gains, and authors stop making small improvements if each one becomes a long negotiation.

**When not:** A change that makes code health worse, or adds a feature nobody wants, should not be approved however polished it is. Emergencies are the only exception to that.

**Example:**

```
The change fixes the bug and adds a test, but you'd have named the helper differently.
Approve, with "Nit: consider calling this parse_amount".
```

**Notes:** Source: google-eng-practices-review: "The Standard of Code Review".
