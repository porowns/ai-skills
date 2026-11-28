---
id: meta/hooks/hook-skill-or-check
title: Choose how a learning is enforced
domain: meta
origin: experience
sources: []
enforce: skill
skills: [meta-digesting-sources, meta-authoring-skills]
hooks: []
updated: 2026-11-28
---

**Rule:** Mark each learning with the enforcement it needs:
- `hook` if it must happen every time at an agent event and can be checked mechanically;
- `check` if a linter or CI can verify it after the fact;
- `skill` if it needs judgment;
- `none` if it's background knowledge.

**Why:** Agents treat skills as guidance and sometimes skip them. Hooks always run, but they are blunt and differ between platforms. Using the lightest tool that reliably works keeps hooks few and skills focused.

**When not:** Creative domains (writing, images) rarely have mechanically checkable rules. Default those to `skill`.

**Example:**

```
"Never commit secrets"          -> hook (before a commit/shell call) + check (CI scan)
"Run the formatter after edits" -> hook (after a file edit)
"Name things by intent"         -> skill
```
