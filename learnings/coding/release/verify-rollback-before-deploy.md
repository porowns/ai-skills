---
id: coding/release/verify-rollback-before-deploy
title: Confirm you can roll back before you deploy
domain: coding
origin: source
sources: [humble-farley-continuous-delivery]
enforce: skill
skills: [coding-changing-safely]
hooks: []
updated: 2026-11-28
---

**Rule:** Before deploying a change, know how you will undo it, and keep the previous version deployable until the new one is proven.

**Why:** Failures in production are found under pressure. If rolling back needs new work (a reverse migration nobody wrote, a config nobody kept), the outage lasts as long as that work takes.

**When not:** Changes that can't be undone by design, such as sending messages or destroying data. For those, the safeguard comes before the change (a dry run, a backup, a human decision).

**Example:**

```
Migration adds a nullable column: rollback = deploy previous build; column is ignored.
Migration drops a column: not rolled back by redeploying -> split it, ship the code change first, drop later.
```

**Notes:** Source: humble-farley-continuous-delivery: chapter on deploying and releasing.
