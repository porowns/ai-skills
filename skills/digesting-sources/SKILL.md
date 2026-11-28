---
name: digesting-sources
description: Turn a book, article, talk or published standard into a structured source digest, and then into actionable Agent Skills. Use when the user shares notes, highlights, chapter summaries or a reference on an engineering topic and wants to capture its lessons, or asks to update skills from something they have read.
license: MIT
metadata:
  version: "0.1.0"
  sources: ""
  updated: "2026-11-28"
---

# Digesting Sources

> **Project overlay:** If a `PROJECT.md` file exists in this skill's folder, read it before applying this skill. It holds the consuming repository's own conventions and learnings. Where it conflicts with this base skill, `PROJECT.md` wins.

The pipeline is **source → digest → skill**. A digest (`sources/<slug>.md`) keeps what a source says, in the user's own words. A skill (`skills/<name>/SKILL.md`) keeps only the rules an agent should act on. Keeping the two apart means skills stay short, while the reasons behind each rule stay on record.

## When to apply

- The user pastes or uploads notes, highlights or summaries from a source.
- The user asks to add a book's ideas to the repo, or to update skills from something new.
- **Not** for repo-specific lessons learned on a project. Those go in that repo's `PROJECT.md` overlays.

## Principles

1. **Paraphrase; don't reproduce.** Digests restate ideas in your own words with chapter or page pointers. Never paste long passages of copyrighted text. A short quote (a sentence) is fine when the wording matters.
2. **Extract rules, not summaries.** For each idea, write the **actionable rule** an agent would follow, and the conditions where it applies or doesn't.
3. **Keep the user's judgment.** Record where the user disagrees with the source or thinks it is dated. The user's view overrides the source.
4. **Generalize before encoding.** A rule only enters a base skill if it applies across projects and stacks. Rules tied to one stack go in a stack-specific skill, or get noted as "candidate for an overlay".
5. **Merge, don't duplicate.** Before creating a skill, check `skills/` for one that already covers the area, and extend it. When two sources conflict, keep the stronger argument in the skill, and note the conflict in both digests.
6. **Trace everything.** Each skill lists its source slugs in `metadata.sources`. Each digest lists the skills it feeds in its `skills:` frontmatter.

## Process

1. Create or open `sources/<author-short-title>.md` from `templates/source.md`.
2. Fill in the *Key ideas* section, one heading per idea: what it says, the actionable rule, and when it applies. Ask the user about anything ambiguous instead of guessing their view.
3. Fill in *Candidate skills*: map ideas to existing or new skills.
4. For each candidate skill, follow the `authoring-skills` skill: extend an existing skill, or scaffold one with `python3 scripts/skills.py new <name>`.
5. Bump the version of every skill you change, and update `metadata.sources`.
6. Set the digest `status: digested` once its ideas are placed. Run `python3 scripts/skills.py validate`.
7. Summarize for the user which rules were added or changed, and in which skills.

## Checklist

- [ ] The digest uses the template frontmatter, and its `skills:` list is current.
- [ ] No long verbatim passages from the source.
- [ ] Every new rule is actionable and generic enough for a base skill.
- [ ] Conflicts with other sources are noted.
- [ ] Skills' `metadata.sources` and versions are updated. `validate` passes.
