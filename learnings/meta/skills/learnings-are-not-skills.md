---
id: meta/skills/learnings-are-not-skills
title: Atomic learnings compose into task-sized skills
domain: meta
origin: experience
sources: []
enforce: skill
skills: [meta-authoring-skills, meta-digesting-sources]
hooks: []
updated: 2026-11-28
---

**Rule:** Capture knowledge as atomic learnings (one rule each). Ship it to agents as a few task-sized skills that synthesize many learnings. Never ship one skill per learning.

**Why:** Every skill's description occupies agent context all the time. Hundreds of tiny skills cost context, cause wrong or conflicting picks, and strip each rule of the guidance around it. Atomic notes are the right unit for writing and checking. Skills are the right unit for using.

**When not:** A learning that stands alone as a complete task procedure can be the only learning a skill cites.

**Example:**

```
learnings/coding/errors/fail-fast.md        ┐
learnings/coding/errors/no-silent-catch.md  ├─> skills/coding-error-handling/
learnings/coding/errors/actionable-msgs.md  ┘
```
