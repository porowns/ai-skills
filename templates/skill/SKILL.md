---
name: {{name}}
description: One or two sentences on what this skill does and the standard it applies. Use when <the concrete situations, file types, or phrases that should trigger it>.
license: MIT
metadata:
  version: "0.1.0"
  learnings: "{{domain}}/topic/learning-one, {{domain}}/topic/learning-two"
  updated: "{{date}}"
---

# {{title}}

> **Project overlay:** If a `PROJECT.md` file exists in this skill's folder, read it before applying this skill. It holds the consuming repository's own conventions and learnings. Where it conflicts with this base skill, `PROJECT.md` wins.
>
> **Background:** If `references/learnings/` exists, it holds the atomic learnings behind these rules. Open one when you need its reasoning, an exception, or an example.

## When to apply

- Situation where this skill applies.
- Situation where it does **not** apply (and what to do instead).

## Principles

The rules, synthesized from the learnings listed in `metadata.learnings`. Combine, order and resolve conflicts between them; don't paste them in one after another.

1. **Rule name.** What to do, and briefly why.
2. **Rule name.** What to do, and briefly why.

## Process

Steps the agent follows when the skill is triggered.

1. Step.
2. Step.

## Checklist

- [ ] A check the agent can verify before calling the work done.

## Examples

One small "do / don't" pair. Put longer examples in `references/`.

## References

- [Deeper detail](references/details.md): open it when <situation>.
