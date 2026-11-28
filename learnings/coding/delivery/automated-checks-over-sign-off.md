---
id: coding/delivery/automated-checks-over-sign-off
title: Prefer automated checks to extra human sign-off
domain: coding
origin: source
sources: [forsgren-accelerate]
enforce: skill
skills: [coding-orchestrating-agents]
hooks: []
updated: 2026-11-28
---

**Rule:** To make a change safer, add an automated check or a peer review rather than another approval step from someone outside the work.

**Why:** In the research behind Accelerate, approval by an external body was linked to slower delivery and was not linked to fewer failed changes. Lightweight peer review plus automated tests did better. Every extra sign-off adds waiting time and spreads responsibility thin.

**When not:** Irreversible or high-stakes actions (production data deletion, payments, public releases) where a human decision is the point. Keep those few and make each one count.

**Example:**

```
Wrong:  add a second approval step before every merge.
Right:  add a CI check that fails when a migration has no down step, and keep the single code review.
```

**Notes:** Source: forsgren-accelerate: findings on change approval. The finding is about organization-level change-approval boards, not every human approval. Don't stretch it to mean that people should never approve anything.
