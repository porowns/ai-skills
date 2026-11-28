# Skills Library

A personal library of **generic, reusable AI agent skills**, distilled from books, articles and standards, and kept portable across **Claude Code, Cursor, OpenAI Codex and Gemini CLI**.

The skills here are a *base layer*. You install them into a project and then adapt them there with project-specific learnings, without forking the base or losing upstream updates.

```
 books, articles, standards
            │  digest (your own words)
            ▼
     sources/<slug>.md           ← what the source says, and what you think of it
            │  distill (actionable rules only)
            ▼
     skills/<name>/SKILL.md      ← generic base skill (this repo)
            │  install
            ▼
 my-app/.agents/skills/<name>/
     ├── SKILL.md                ← base, managed by the installer
     └── PROJECT.md              ← my-app's own conventions and lessons (never overwritten)
```

## Layout

| Path | Purpose |
|---|---|
| `skills/` | The base skills. One flat folder per skill, each with a `SKILL.md` and optional `references/`, `scripts/` and `assets/`. |
| `sources/` | Digests of books and other sources, using `templates/source.md`. |
| `templates/` | Scaffolds for new skills and source digests. |
| `scripts/skills.py` | CLI to scaffold, validate, install and check drift. Python 3.9+, no dependencies. |
| `platforms.json` | Where each platform looks for skills. Update this one file when a tool changes its paths. |
| `AGENTS.md` | Instructions for any agent working *in this repo*. `CLAUDE.md` and `GEMINI.md` import it. |
| `.claude/skills`, `.agents/skills` | Symlinks to `skills/`, so every agent can use these skills while you work on this repo. |
| `.claude-plugin/` | Lets Claude Code install this repo as a plugin marketplace. |

## Platform support

All four tools now read the same open [Agent Skills](https://agentskills.io) format: a folder with a `SKILL.md` that has `name` and `description` frontmatter. They differ only in where they look:

| Platform | Project skills | User skills | Reads `AGENTS.md`? |
|---|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` | via `@AGENTS.md` in `CLAUDE.md` |
| OpenAI Codex | `.agents/skills/` | `~/.agents/skills/` | yes |
| Gemini CLI | `.gemini/skills/` or `.agents/skills/` | `~/.gemini/skills/` or `~/.agents/skills/` | via `@AGENTS.md` in `GEMINI.md` |
| Cursor | `.cursor/skills/`, `.agents/skills/` or `.claude/skills/` | `~/.cursor/skills/` or `~/.agents/skills/` | yes |

The installer puts real files in `.agents/skills/` (read by Codex, Gemini and Cursor) and symlinks `.claude/skills/<name>` to them for Claude Code. If your Cursor version misses `.agents/skills`, add `--platforms cursor-native` to also link `.cursor/skills`.

## Quick start

```bash
python3 scripts/skills.py list
```

```bash
python3 scripts/skills.py new error-handling
```

```bash
python3 scripts/skills.py validate
```

### Use the skills in another project

```bash
python3 scripts/skills.py install --target ../my-app
```

```bash
python3 scripts/skills.py install --target ../my-app --skills adapting-skills,error-handling --platforms claude,cursor
```

Then, in `my-app`, ask your agent to *"adapt the installed skills to this repo"*. The `adapting-skills` skill writes `PROJECT.md` overlays based on the actual codebase. Commit `.agents/skills/` and `.claude/skills/` in that repo.

Later, see what has changed and pull updates:

```bash
python3 scripts/skills.py status --target ../my-app
```

```bash
python3 scripts/skills.py install --target ../my-app
```

`status` reports, for each skill, whether an update is available, whether its base files were edited locally (which blocks updates; move those edits into `PROJECT.md`), and whether it has a `PROJECT.md`. Install never touches `PROJECT.md`.

### Use the skills everywhere (user scope)

```bash
python3 scripts/skills.py install --user
```

This installs into `~/.agents/skills` and `~/.claude/skills`, so the skills are available in every project, without overlays.

### Claude Code plugin (optional)

The repo is also a Claude Code plugin marketplace:

```
/plugin marketplace add porowns/claude-skills
/plugin install skills-library@skills-library
```

## Conventions

- **Generic in the base, specific in the overlay.** Base skills never name a project, team, path or stack unless the skill is about that tool.
- **Every base `SKILL.md` tells the agent to read `PROJECT.md` first.** The validator enforces this.
- **Flat `skills/`**: Gemini CLI only discovers skills one level deep.
- **Semver in `metadata.version`**: patch for wording, minor for a new rule, major for a changed or removed rule.
- **Trace rules to sources** with `metadata.sources` (skill → digest) and `skills:` (digest → skill).
- **Paraphrase sources.** Digests are your notes in your own words, not copies of copyrighted text.

See the seed skills for the workflow itself: [`authoring-skills`](skills/authoring-skills/SKILL.md), [`digesting-sources`](skills/digesting-sources/SKILL.md) and [`adapting-skills`](skills/adapting-skills/SKILL.md).
