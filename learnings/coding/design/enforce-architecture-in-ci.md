---
id: coding/design/enforce-architecture-in-ci
title: Enforce architecture rules with automated checks
domain: coding
origin: source
sources: [ford-building-evolutionary-architectures]
enforce: check
skills: [coding-designing-systems]
hooks: []
updated: 2026-11-28
---

**Rule:** Turn each important architecture rule into an automated check that runs in CI, instead of relying on reviewers to remember it.

**Why:** Architecture rules written only in documents erode one small exception at a time. An automated check (the book calls these fitness functions) catches the violation in the change that introduces it, when it is cheapest to fix.

**When not:** Rules that need judgment and can't be checked mechanically. Keep those in review guidance rather than writing a brittle check.

**Example:**

```
CI rule: nothing under src/domain/ may import from src/web/.
Tools: dependency-cruiser (JS/TS), import-linter (Python), ArchUnit (Java).
```

**Notes:** Source: ford-building-evolutionary-architectures: fitness functions.
