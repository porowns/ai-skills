---
id: meta/skills/description-is-the-trigger
title: The description is the trigger
domain: meta
origin: source
sources: [agentskills-spec]
enforce: check
skills: [meta-authoring-skills]
hooks: []
updated: 2026-11-28
---

**Rule:** Write every skill description as "what it does" plus "Use when ..." with concrete tasks, file types and phrases. Keep it under 1024 characters.

**Why:** Agents see only the name and description until they decide to load a skill. A vague description means the skill never gets loaded, or gets loaded for the wrong task.

**When not:** Never skip it. A skill the user only invokes by name still needs a description, so it shows up in listings.

**Example:**

```
Weak:   Helps with tests.
Strong: Write and review automated tests using arrange-act-assert and one behavior per test.
        Use when adding tests, fixing flaky tests, or reviewing changes to test files.
```
