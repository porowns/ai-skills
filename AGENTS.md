# Agent instructions

This repository is a library of **generic, cross-platform Agent Skills**. It is used as the base layer for other repositories. It contains no application code.

## What lives where

- `skills/<name>/SKILL.md`: base skills (the open Agent Skills format). Keep `skills/` flat, one folder per skill.
- `sources/<slug>.md`: digests of books, articles and standards, written in the owner's words.
- `templates/`: scaffolds. `templates/skill/` for skills, `templates/source.md` for digests.
- `scripts/skills.py`: the CLI (`list`, `new`, `validate`, `install`, `status`).
- `platforms.json`: the skill discovery paths for each platform.

## Rules

1. **Use the repo's own skills.** To create or edit a skill, follow `skills/authoring-skills`. To turn reading notes into skills, follow `skills/digesting-sources`.
2. **Keep base skills generic.** No project names, company names, internal paths or stack assumptions, unless the skill is explicitly about that technology.
3. **Keep the Project overlay note** at the top of every `SKILL.md`. It is how consuming repos layer in their specifics.
4. **Only use portable frontmatter**: `name`, `description`, `license`, `compatibility`, `metadata`. Repo data goes under `metadata`: `version` is required, `sources` and `updated` are recommended. Use one-line values only (see `skills/authoring-skills/references/frontmatter.md`).
5. **Bump `metadata.version`** whenever you change a skill's behavior.
6. **Don't paste copyrighted text.** Paraphrase, and cite chapter or page.
7. **Run `python3 scripts/skills.py validate` before committing.** CI runs it too.
8. **When a platform changes its skill paths,** update `platforms.json` and the table in `README.md`. Don't hard-code paths elsewhere.
