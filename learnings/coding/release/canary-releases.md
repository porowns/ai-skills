---
id: coding/release/canary-releases
title: Release to a small share of traffic first
domain: coding
origin: source
sources: [beyer-sre-workbook]
enforce: skill
skills: [coding-changing-safely]
hooks: []
updated: 2026-11-28
---

**Rule:** Release a risky change to a small share of users or servers first, compare its error and latency metrics with the rest, and widen the release only if they match.

**Why:** Some failures only appear under real traffic. A canary limits how many users see them and gives a direct comparison against the unchanged population, so a bad change is caught and reverted while it is still small.

**When not:** Systems without enough traffic or monitoring to tell a canary from the baseline, and changes that can't run in two versions at once (some schema changes).

**Example:**

```
5% of traffic for 30 minutes; promote if the canary's error rate is within the baseline's normal range, otherwise roll back.
```

**Notes:** Source: beyer-sre-workbook: Ch. 16, Canarying Releases.
