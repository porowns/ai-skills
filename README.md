# Skills Library

A personal, public library of **generic AI agent knowledge**, digested from books, articles and experience, and kept portable across **Claude Code, Cursor, OpenAI Codex and Gemini CLI**.

It covers several domains (coding, interface design, creative writing, image generation and more). Each one is built from **atomic learnings**, which are composed into task-sized **skills** and, where a rule must always be enforced, **hooks**. Projects install the skills and hooks as a base layer, then adapt them locally without forking.

```
   books, articles, standards              lessons from your own work
              │ digest                              │ generalize + de-identify
              ▼                                     ▼
       sources/<slug>.md ──extract──> learnings/<domain>/<topic>/<slug>.md    one rule each
                                              │
                         ┌────────────────────┴────────────────────┐
                         ▼ compose (judgment)                       ▼ enforce (always)
              skills/<domain>-<topic>/SKILL.md          hooks/<domain>/<domain>-<name>/
                         │                                          │
                         └──────────────── install ─────────────────┘
                                              ▼
                 my-app/.agents/skills/coding-testing/
                     ├── SKILL.md                    base, replaced on update
                     ├── references/learnings/       the learnings it was built from
                     └── PROJECT.md                  my-app's own rules (never overwritten)
```

## Why three layers

- **Learnings are atomic** (one rule, why, when not, example). That makes them easy to write, check, merge and trace back to a source.
- **Skills are task-sized.** Every skill's description sits in the agent's context, so a few coherent skills work far better than hundreds of tiny ones. A skill is a *synthesis* of its learnings, not the learnings pasted together.
- **Hooks are for rules that must happen every time** and can be checked mechanically (formatting, secret scanning). Everything that needs judgment stays in a skill. Each learning records which applies: `enforce: skill | hook | check | none`.

## Layout

| Path | Purpose |
|---|---|
| `sources/` | One digest per source: a map of it, which learnings it produced, your disagreements. |
| `learnings/<domain>/<topic>/` | Atomic learnings, each a short readable lesson. Browse them in [`learnings/INDEX.md`](learnings/INDEX.md). Not discovered by agents directly. |
| `skills/<domain>-<topic>/` | Skills (open Agent Skills format). Flat, with a domain prefix. |
| `hooks/<domain>/<domain>-<name>/` | Portable hook script, plus a config snippet for each platform. |
| `templates/` | Scaffolds used by `scripts/skills.py new`. |
| `domains.json` | The list of domains. Add one here before using it. |
| `platforms.json` | Where each platform looks for skills and hook config. Update it when tools change. |
| `scripts/skills.py` | CLI: `list`, `new`, `validate`, `install`, `status`. Python 3.9+, no dependencies. |
| `AGENTS.md` | Rules for agents working in this repo. `CLAUDE.md` and `GEMINI.md` import it. |
| `.claude/skills`, `.agents/skills` | Symlinks to `skills/`, so agents can use the library's meta skills while working on it. |

## Privacy: this repo is public

Lessons from a job or private project are welcome, but only as **general principles**. Three things keep it that way:

1. **The `meta-generalizing-learnings` skill.** Tell your agent *"add this lesson to my skills library"* from any project. It tests whether the lesson generalizes, strips names, paths, numbers and copied code, writes a fresh neutral example, records only `origin: experience`, and asks you to approve the text before writing it.
2. **A privacy scan in `validate`.** It flags emails, private IPs, internal hostnames, personal paths, tokens and ticket references, plus every term in your **local** denylist. CI runs the same scan on every push.
3. **A private denylist that never enters git.** Put your employer, clients, products, codenames and colleagues, one per line, in `~/.config/skills-library/private-terms` (or a git-ignored `.private-terms` in the repo root). Committing that list would publish exactly what it protects, so CI only sees the generic patterns. Your local pre-commit hook sees everything.

Enable the pre-commit check once per clone:

```bash
git config core.hooksPath .githooks
```

If something private does get committed, deleting it in a new commit isn't enough: it stays in git history. See the last step of `meta-generalizing-learnings`.

## Platform support

All four tools read the open [Agent Skills](https://agentskills.io) format. They only differ in where they look:

| Platform | Project skills | User skills | Hook config | Reads `AGENTS.md`? |
|---|---|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` | `.claude/settings.json` | via `@AGENTS.md` in `CLAUDE.md` |
| OpenAI Codex | `.agents/skills/` | `~/.agents/skills/` | `.codex/hooks.json` | yes |
| Gemini CLI | `.agents/skills/` or `.gemini/skills/` | `~/.agents/skills/` | `.gemini/settings.json` | via `@./AGENTS.md` in `GEMINI.md` |
| Cursor | `.agents/skills/`, `.cursor/skills/` or `.claude/skills/` | `~/.agents/skills/` or `~/.cursor/skills/` | `.cursor/hooks.json` | yes |

The installer writes real files to `.agents/skills/` and symlinks `.claude/skills/<name>` to them. If your Cursor version misses `.agents/skills`, add `--platforms cursor-native`.

## Quick start

```bash
python3 scripts/skills.py list
```

```bash
python3 scripts/skills.py new source author-short-title
```

```bash
python3 scripts/skills.py new learning coding/error-handling/fail-fast
```

```bash
python3 scripts/skills.py new skill coding-error-handling
```

```bash
python3 scripts/skills.py new hook coding-format-on-edit
```

```bash
python3 scripts/skills.py validate
```

In practice, you'll mostly talk to your agent: *"digest these notes on <book>"*, *"add this lesson to my skills library"*, or *"fold the new testing learnings into the coding-testing skill"*. The meta skills handle the mechanics.

### Use it in another project

```bash
python3 scripts/skills.py install --target ../my-app --domains coding,meta
```

```bash
python3 scripts/skills.py install --target ../my-novel --domains writing,meta
```

```bash
python3 scripts/skills.py install --target ../my-app --hooks coding-format-on-edit
```

Then, in that project, ask your agent to *"adapt the installed skills to this repo"*. The `meta-adapting-skills` skill writes `PROJECT.md` overlays based on the actual project. Commit `.agents/` and `.claude/skills/` there.

Check for updates, and pull them in:

```bash
python3 scripts/skills.py status --target ../my-app
```

```bash
python3 scripts/skills.py install --target ../my-app --domains coding,meta
```

To install for every project (no overlays):

```bash
python3 scripts/skills.py install --user --domains meta
```

### Claude Code plugin (optional)

```
/plugin marketplace add porowns/claude-skills
/plugin install skills-library@skills-library
```

The plugin ships skills only. Their learnings are bundled when you use `install`, not through the plugin.
