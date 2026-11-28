---
name: {{name}}
version: "0.1.0"
domain: {{domain}}
entry: hook.py
event: after-edit        # neutral name; see the event table in hooks/README.md
blocking: false          # true if the hook can stop the agent's action
learnings: []            # learning ids this hook enforces
platforms: [claude, codex, gemini, cursor]
updated: {{date}}
---

# {{title}}

**What it does:** One sentence.

**Why it's a hook, not a skill rule:** The learning it enforces must happen *every time* and can be checked mechanically.

## Behavior

- Input: what the hook reads (file path, shell command, ...).
- Pass: what happens when the check passes.
- Fail: what it reports (and whether it blocks).

## Requirements

- Python 3.9+. List any other tool the script calls (formatter, linter, ...).

## Installing

`python3 scripts/skills.py install --target <repo> --hooks {{name}}` copies this folder to `<repo>/.agents/hooks/{{name}}/`. Then merge `platforms/<platform>.json` into that platform's hook config (listed in `platforms.json` under `hooks`). Check event names and fields against each platform's docs: they change.
