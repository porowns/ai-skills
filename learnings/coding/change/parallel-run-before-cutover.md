---
id: coding/change/parallel-run-before-cutover
title: Run old and new side by side before switching
domain: coding
origin: source
sources: [newman-monolith-to-microservices]
enforce: skill
skills: [coding-changing-safely]
hooks: []
updated: 2026-11-28
---

**Rule:** Before switching to a new implementation of important behaviour, run it alongside the old one on the same inputs, compare the results and switch only when they agree.

**Why:** Tests cover the cases you thought of; real traffic covers the ones you didn't. Comparing outputs on live inputs finds differences before users do, while the old implementation still serves the answer.

**When not:** Behaviour with side effects you can't run twice (sending email, charging cards) unless the new path can run in a dry-run mode.

**Example:**

```
For a week, compute tax with both engines, return the old result, and log every order where they differ by more than a cent.
```

**Notes:** Source: newman-monolith-to-microservices: Ch. 3, parallel run pattern.
