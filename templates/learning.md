---
id: {{id}}
title: {{title}}
domain: {{domain}}
origin: source        # source (a book, article or standard) | experience (generalized from real work; never name where)
sources: []           # source slugs from sources/, required when origin is source
enforce: skill        # skill (needs judgment) | hook (always, at an agent event) | check (lint/CI) | none
skills: []            # skills that use this learning
hooks: []             # hooks that enforce it
updated: {{date}}
---

**Rule:** One imperative sentence an agent can follow or check.

**Why:** The reasoning in two or three sentences, in your own words.

**When not:** Where the rule doesn't apply, or what it trades off.

**Example:**

```
Small, neutral illustration: generic domain (orders, users, widgets), no real project code.
```

**Notes:** Source location (chapter or page), and any disagreements with other learnings. Optional.
