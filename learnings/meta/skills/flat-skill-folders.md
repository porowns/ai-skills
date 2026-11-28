---
id: meta/skills/flat-skill-folders
title: Keep skill folders flat and group them by name prefix
domain: meta
origin: source
sources: [agentskills-spec]
enforce: check
skills: [meta-authoring-skills]
hooks: []
updated: 2026-11-28
---

**Rule:** Put every skill directly under the skills folder, and show its group with a name prefix (`coding-…`, `writing-…`) rather than nested folders.

**Why:** Some platforms only discover skills one folder deep. Nested category folders work in one tool and silently vanish in another.

**When not:** Material that agents don't discover directly (learnings, sources, hooks) can be nested freely.

**Example:**

```
skills/coding-error-handling/SKILL.md       ✓
skills/coding/error-handling/SKILL.md       ✗ invisible to some platforms
```
