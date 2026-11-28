# Learnings

Atomic knowledge units: **one rule per file**, at `learnings/<domain>/<topic>/<slug>.md`.

```bash
python3 scripts/skills.py new learning coding/error-handling/fail-fast
```

```bash
python3 scripts/skills.py list --domain coding
```

Each learning has:

| Field | Meaning |
|---|---|
| `id` | Its path without `.md`. Used to reference it from skills, hooks and sources. |
| `origin` | `source` (from a digest in `sources/`) or `experience` (generalized from real work; **never say where**). |
| `sources` | Source slugs. Required when `origin: source`. |
| `enforce` | `skill` (needs judgment), `hook` (must happen every time at an agent event), `check` (lint/CI), or `none`. |
| `skills`, `hooks` | What uses this learning. They must point back here (`metadata.learnings` / `learnings:`). |

The body is **Rule** (one imperative sentence), **Why**, **When not**, **Example** (newly written, neutral domain), and optional **Notes**.

## How learnings reach agents

Agents don't scan this folder. Learnings reach agents in two ways:

- **Through skills.** A skill synthesizes several learnings into one task-sized workflow. When the skill is installed into a project, the learnings it cites are copied into `references/learnings/`, so the agent can open them for the reasoning and edge cases.
- **Through hooks.** A hook enforces a learning mechanically. The learning explains why the hook exists.

## Rules for this folder

- One idea per file. If the Rule needs "and", split it.
- Your own words. Examples are made up, not copied from the source or from private work.
- Lessons from a job or private project go through the `meta-generalizing-learnings` skill first. This repo is public.
