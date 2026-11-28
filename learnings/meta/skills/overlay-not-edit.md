---
id: meta/skills/overlay-not-edit
title: Adapt base skills through overlays, not edits
domain: meta
origin: experience
sources: []
enforce: check
skills: [meta-adapting-skills]
hooks: []
updated: 2026-11-28
---

**Rule:** In a consuming repo, write project-specific rules in `<skill>/PROJECT.md`. Never edit the installed base files.

**Why:** If the base stays untouched, library updates can replace it safely while the project's own knowledge survives. Edited base files block updates or get overwritten.

**When not:** When the base rule is wrong *everywhere*, fix it in the library instead, and reinstall.

**Example:**

```
.agents/skills/coding-testing/SKILL.md     <- base, replaced on update
.agents/skills/coding-testing/PROJECT.md   <- "this repo uses table-driven tests in tests/unit/"
```
