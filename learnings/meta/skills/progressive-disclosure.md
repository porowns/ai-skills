---
id: meta/skills/progressive-disclosure
title: Load detail only when it is needed
domain: meta
origin: source
sources: [agentskills-spec]
enforce: check
skills: [meta-authoring-skills]
hooks: []
updated: 2026-11-28
---

**Rule:** Keep SKILL.md under about 500 lines. Put long examples, tables and edge cases in `references/`, and link to each file with the situation in which to open it.

**Why:** Skills load in stages: metadata always, the body when triggered, references only on demand. A short body leaves context for the actual task.

**When not:** A small skill that fits comfortably in one file doesn't need a `references/` folder.

**Example:**

```
- [Migration edge cases](references/migrations.md): open it when a schema change drops a column.
```
