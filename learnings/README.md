# Learnings

Atomic knowledge units: **one rule per file**, at `learnings/<domain>/<topic>/<slug>.md`. Each one is written to be read by a person as a short lesson, as well as by agents.

**Browse them all in the [index](INDEX.md).**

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

The body reads like a short lesson:

1. `# Title` and a one-sentence **Rule**.
2. A plain-language explanation: the idea, and what goes wrong without it.
3. **Why it works**: the reasoning or evidence, and how strong it is.
4. **When it doesn't apply**: limits and trade-offs.
5. **Example**: newly written, in a neutral domain.
6. **Go deeper**: the original author and work, and the digest it came through.
7. **Related**: links to neighboring learnings.

After adding or renaming learnings, run `python3 scripts/skills.py index`. `validate` fails if the index is stale.

## How learnings reach agents

Agents don't scan this folder. Learnings reach agents in two ways:

- **Through skills.** A skill synthesizes several learnings into one task-sized workflow. When the skill is installed into a project, the learnings it cites are copied into `references/learnings/`, so the agent can open them for the reasoning and edge cases.
- **Through hooks.** A hook enforces a learning mechanically. The learning explains why the hook exists.

## Rules for this folder

- One idea per file. If the Rule needs "and", split it.
- Your own words. Examples are made up, not copied from the source or from private work.
- Lessons from a job or private project go through the `meta-generalizing-learnings` skill first. This repo is public.
