---
title: "Agent Skills specification and platform docs"
author: "agentskills.io; Anthropic, OpenAI, Google and Cursor documentation"
year: 2026
type: standard
slug: agentskills-spec
status: digested
learnings: [meta/skills/description-is-the-trigger, meta/skills/progressive-disclosure, meta/skills/flat-skill-folders]
---

# Agent Skills specification: digest

## Why this source

This is the shared format that makes one skill folder work in Claude Code, Codex, Gemini CLI and Cursor. Everything in this library depends on it. It's high trust, but the platform docs change often.

## Overview

- A skill is a folder containing `SKILL.md` (YAML frontmatter with `name` and `description`, then Markdown), plus optional `scripts/`, `references/` and `assets/`.
- Agents load skills progressively: metadata at startup, the body when triggered, other files on demand.
- Discovery paths differ per tool. They are recorded in `platforms.json`.

## Learnings extracted

| Learning | Location | Notes |
|---|---|---|
| `meta/skills/description-is-the-trigger` | spec: frontmatter | |
| `meta/skills/progressive-disclosure` | spec: progressive disclosure | |
| `meta/skills/flat-skill-folders` | Gemini CLI docs: discovery | Platform quirk. Recheck it over time. |

## Disagreements and caveats

- The docs have moved paths before (Codex has used both `.codex/skills` and `.agents/skills`). Recheck when a tool stops finding skills.
- Some Cursor versions were reported to miss `.agents/skills`. `.cursor/skills` is the fallback.

## Not extracted

- `allowed-tools`: experimental, and treated differently by each platform.
