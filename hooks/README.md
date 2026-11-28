# Hooks

Hooks are scripts that an agent platform runs automatically on an event, such as before a shell command or after a file edit. Use a hook only for a learning with `enforce: hook`: one that must happen **every time** and can be checked **mechanically**. Everything that needs judgment belongs in a skill.

```
hooks/<domain>/<domain>-<name>/
├── HOOK.md               what it enforces, its event, which learnings justify it
├── hook.py               portable logic: reads the platform's JSON from stdin, exits 0 (ok) or 2 (block)
└── platforms/
    ├── claude.json       snippet to merge into .claude/settings.json
    ├── codex.json        … into .codex/hooks.json
    ├── gemini.json       … into .gemini/settings.json
    └── cursor.json       … into .cursor/hooks.json
```

```bash
python3 scripts/skills.py new hook coding-format-on-edit
```

```bash
python3 scripts/skills.py install --target ../my-app --hooks coding-format-on-edit
```

Hooks are **opt-in** at install time, because they run code on your machine. The installer copies the hook to `<repo>/.agents/hooks/<name>/` and prints which snippet to merge into which config file. It doesn't edit your platform settings itself.

## Events across platforms

The platforms name their events differently, and their support changes over time. Check the docs linked in `platforms.json` before relying on a mapping.

| Neutral event | Claude Code | Codex | Gemini CLI | Cursor |
|---|---|---|---|---|
| before-shell | `PreToolUse` (matcher `Bash`) | `PreToolUse` (matcher `Bash`) | `BeforeTool` (matcher `run_shell_command`) | `beforeShellExecution` |
| after-edit | `PostToolUse` (matcher `Edit\|Write`) | `PostToolUse` (tool support varies) | `AfterTool` (matcher `write_file\|replace`) | `afterFileEdit` |
| before-tool | `PreToolUse` | `PreToolUse` | `BeforeTool` | `preToolUse` |
| session-start | `SessionStart` | `SessionStart` | `SessionStart` | `sessionStart` |
| stop | `Stop` | `Stop` | `AfterAgent` | `stop` |

## Writing a portable hook

- Do the work in `hook.py`, and keep each platform's JSON to wiring only. `normalize()` in the template maps each platform's input fields to one shape.
- Be fast (a second or two at most) and deterministic. Don't make network calls unless the hook's whole point needs them.
- On a block, print a short, actionable message to stderr. The agent reads it.
- Keep hooks generic. Project-specific paths and commands go in the consuming repo, which can edit its copy of the platform JSON.
- Creative domains rarely need hooks. Most hooks will be in `coding`.

The hooks here are **agent** hooks. This repo also has a **git** pre-commit hook in `.githooks/`, which runs the validator and privacy scan before each commit. That one is separate.
