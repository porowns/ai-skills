---
id: coding/design/state-non-goals
title: List non-goals in a design
domain: coding
origin: source
sources: [ubl-design-docs-at-google]
enforce: skill
skills: [coding-designing-systems]
hooks: []
updated: 2026-11-28
---

**Rule:** In a design, list the things that could reasonably be goals but deliberately aren't.

**Why:** Non-goals fix the scope and make the trade-offs visible, so reviewers don't judge the design against requirements it never had and implementers don't build them anyway. A non-goal is not a negated goal ("must not crash"); it is a plausible goal you chose to exclude.

**When not:** Very small designs where the scope is obvious from one sentence.

**Example:**

```
Goals: let users export their invoices as CSV.
Non-goals: PDF export; scheduled exports; exports larger than 10,000 rows.
```

**Notes:** Source: ubl-design-docs-at-google: "Goals and non-goals".
