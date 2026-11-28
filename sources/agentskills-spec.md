---
title: "Agent Skills specification and platform docs"
author: "agentskills.io; Anthropic, OpenAI, Google and Cursor documentation"
year: 2026
type: standard
slug: agentskills-spec
status: digested
skills: [authoring-skills]
---

# Agent Skills specification: digest

## Why this source

This is the shared format that makes one skill folder work in Claude Code, Codex, Gemini CLI and Cursor. Every skill in this repo depends on it.

## Key ideas

### A skill is a folder with SKILL.md

- YAML frontmatter (`name`, `description` required), then Markdown instructions. Optional `scripts/`, `references/` and `assets/`.
- **Actionable rule:** the folder name equals `name`, which is lowercase-hyphenated and at most 64 characters.

### Progressive disclosure

- At startup, agents load only `name` and `description`. The body loads when the skill is triggered, and referenced files load only when needed.
- **Actionable rule:** the description must carry the trigger conditions. Keep the body short, and push depth into `references/`.

### Discovery paths differ per tool

- Claude Code: `.claude/skills`. Codex: `.agents/skills`. Gemini CLI: `.gemini/skills` or `.agents/skills`. Cursor: `.cursor/skills`, `.agents/skills` or `.claude/skills`.
- **Actionable rule:** keep one canonical copy, and mirror it with symlinks. Keep the paths in one config file (`platforms.json`).

## Disagreements and caveats

- Platform docs have changed often (e.g. Codex has used both `.codex/skills` and `.agents/skills`). Recheck the docs when a tool stops finding skills.
- Some Cursor versions were reported to miss `.agents/skills`. `.cursor/skills` is the fallback.

## Candidate skills

| Skill | Rules it contributes | Status |
|---|---|---|
| `authoring-skills` | all of the above | drafted |
