---
name: {{name}}
description: One or two sentences on what this skill does and the standard it applies. Use when <the concrete situations, file types, or phrases that should trigger it>.
license: MIT
metadata:
  version: "0.1.0"
  sources: "source-slug-1, source-slug-2"
  updated: "{{date}}"
---

# {{title}}

> **Project overlay:** If a `PROJECT.md` file exists in this skill's folder, read it before applying this skill. It holds the consuming repository's own conventions and learnings. Where it conflicts with this base skill, `PROJECT.md` wins.

## When to apply

- Situation where this skill applies.
- Situation where it does **not** apply (and what to do instead).

## Principles

The short list of rules distilled from the sources. Each rule should be something an agent can act on or check, not a summary of a chapter.

1. **Rule name.** What to do, and briefly why.
2. **Rule name.** What to do, and briefly why.

## Process

Steps the agent follows when the skill is triggered.

1. Step.
2. Step.

## Checklist

- [ ] A check the agent can verify before calling the work done.

## Examples

Show one small "before / after" or "do / don't" pair. Keep big examples in `references/`.

## References

- [Deeper detail](references/details.md): load only when needed.
- Sources: see `metadata.sources`; digests live in the base repo under `sources/`.
