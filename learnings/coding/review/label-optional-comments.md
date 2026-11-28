---
id: coding/review/label-optional-comments
title: Label review comments that aren't required
domain: coding
origin: source
sources: [google-eng-practices-review]
enforce: skill
skills: [coding-reviewing-code]
hooks: []
updated: 2026-11-28
---

**Rule:** Prefix review comments that don't block approval with a label such as "Nit:", "Optional:" or "FYI:".

**Why:** Without labels, authors treat every comment as mandatory, and small preferences cost as much time as real defects. Labels separate what must change from what is polish or background.

**When not:** A comment that must be fixed needs no label; unlabelled should mean required.

**Example:**

```
Nit: trailing whitespace on line 40.
Optional: this loop could be a list comprehension.
FYI: the retry helper in utils/ does the same thing, for next time.
```

**Notes:** Source: google-eng-practices-review: "How to write code review comments".
