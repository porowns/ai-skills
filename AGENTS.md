# Agent instructions

This repository is a **public** library of generic, cross-platform agent knowledge: atomic learnings, the skills composed from them, and hooks. Other repositories install it as a base layer. It contains no application code.

## Structure

| Path | What | Discovered by agents? |
|---|---|---|
| `sources/<slug>.md` | Digest of a book, article or standard: a map of it plus the owner's view | no |
| `learnings/<domain>/<topic>/<slug>.md` | One atomic rule each, written as a short readable lesson (browse `learnings/INDEX.md`) | no (bundled into skills at install) |
| `skills/<domain>-<topic>/SKILL.md` | Task-sized synthesis of learnings (open Agent Skills format) | yes |
| `hooks/<domain>/<domain>-<name>/` | Mechanical enforcement of a learning on agent events | when installed |
| `domains.json` | Allowed domains: `coding`, `design`, `writing`, `image`, `meta`, … | |
| `platforms.json` | Skill and hook paths for each platform | |
| `scripts/skills.py` | `list`, `new`, `validate`, `install`, `status` | |

The flow is: source → learnings → skills (judgment) and hooks (always enforced).

## Rules

1. **This repo is public. Nothing identifying goes in.** No names of employers, clients, products, codenames, colleagues, internal systems, repos, URLs, paths, tickets or business numbers, and no code or text copied from private work. A lesson from another project or job **must** go through `skills/meta-generalizing-learnings` before it is written here. Never note where a lesson came from, including in commit messages.
2. **Use the library's own skills:**
   - reading notes → `meta-digesting-sources`;
   - lessons from private work → `meta-generalizing-learnings`;
   - creating or editing skills → `meta-authoring-skills`.
3. **One learning = one rule, written to teach a person.** Use the format in `templates/learning.md`. Skills synthesize several learnings; never create one skill per learning. Run `python3 scripts/skills.py index` after adding learnings.
4. **Domain prefixes.** Skill and hook names start with a domain from `domains.json`. Keep `skills/` flat.
5. **Keep links in both directions.** Skill `metadata.learnings` ↔ learning `skills:`. Hook `learnings:` ↔ learning `hooks:`. Source `learnings:` ↔ learning `sources:`.
6. **Keep the Project overlay note** at the top of every `SKILL.md`, and use only portable frontmatter (`name`, `description`, `license`, `compatibility`, `metadata`), with one-line values.
7. **Bump versions** when behavior changes: `metadata.version` for skills, `version` for hooks.
8. **Paraphrase sources.** No long verbatim passages from copyrighted works. Write new examples.
9. **Run `python3 scripts/skills.py validate` before committing.** It checks structure, links and privacy. Fix privacy findings by generalizing the text. Use `privacy:allow` only for a match that is genuinely public.
10. **Never write private terms into the repo.** The denylist lives outside git (`.private-terms` or `~/.config/skills-library/private-terms`).
