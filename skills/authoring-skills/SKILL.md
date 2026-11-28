---
name: authoring-skills
description: Write or revise an Agent Skill (a SKILL.md folder) that works across Claude Code, Cursor, OpenAI Codex and Gemini CLI. Use when creating a new skill, splitting or merging skills, tightening a skill's description so it triggers reliably, or reviewing a skill before it is committed.
license: MIT
metadata:
  version: "0.1.0"
  sources: "agentskills-spec"
  updated: "2026-11-28"
---

# Authoring Skills

> **Project overlay:** If a `PROJECT.md` file exists in this skill's folder, read it before applying this skill. It holds the consuming repository's own conventions and learnings. Where it conflicts with this base skill, `PROJECT.md` wins.

## When to apply

- Creating a new skill, or reworking an existing one.
- A skill isn't being picked up when it should be, or is picked up when it shouldn't be.
- **Not** for one-off instructions that only matter in one repo: those belong in that repo's `AGENTS.md` or in a skill's `PROJECT.md` overlay.

## Principles

1. **One skill, one job.** A skill covers one coherent area (e.g. "error handling", not "backend best practices"). If the description needs "and" twice, split it.
2. **The description is the trigger.** Agents see only `name` + `description` until they decide to load a skill. State *what* it does and *when to use it* ("Use when ...") with concrete nouns: file types, tasks, phrases a user would say. Max 1024 characters.
3. **Instructions, not essays.** Write imperative, checkable rules. Cut background the model already knows. Every line should change behavior.
4. **Progressive disclosure.** Keep `SKILL.md` under ~500 lines. Put long examples, tables and edge cases in `references/*.md`, deterministic helpers in `scripts/`, and templates in `assets/`, and link to them from `SKILL.md` saying *when* to read each.
5. **Generic in the base, specific in the overlay.** Base skills state the general standard. Never hard-code a framework, path or team name unless the skill is explicitly about that tool. Anything project-specific goes in `PROJECT.md` in the consuming repo.
6. **Platform-neutral.** Don't rely on one vendor's tool names or features. Say "search the codebase" rather than naming a specific tool. If a step really needs a platform feature, say what to do without it too.
7. **Cite sources.** List the source digest slugs in `metadata.sources` so each rule can be traced back to its source and revisited.

## Process

1. Scaffold it: `python3 scripts/skills.py new <skill-name>` (lowercase, hyphens, folder name = `name`).
2. Write the description first, then the rules. Test the description: would an agent pick it for three realistic prompts, and skip it for two near-misses?
3. Fill in *When to apply*, *Principles*, *Process*, *Checklist*. Delete sections that add nothing.
4. Move anything long into `references/`, and link to it with a one-line reason to open it.
5. Keep the **Project overlay** note at the top. The validator requires it.
6. Bump `metadata.version` (semver: patch = wording, minor = new rule, major = changed or removed rule), and update `metadata.updated`.
7. Run `python3 scripts/skills.py validate`, and fix every error.

## Checklist

- [ ] `name` matches the folder name and is lowercase-hyphenated.
- [ ] `description` says what the skill does and "Use when ...", in under 1024 characters.
- [ ] The Project overlay note is present.
- [ ] No project-specific names, paths or stack assumptions in the base.
- [ ] Every rule is actionable and, where possible, checkable.
- [ ] Relative links resolve. `references/` files are linked with a reason to open them.
- [ ] Version bumped. `validate` passes.

## Examples

**Weak description:** `Helps with tests.`

**Strong description:** `Write and review automated tests using the test pyramid, arrange-act-assert, and one-behavior-per-test rules. Use when adding tests, fixing flaky tests, or reviewing a pull request that changes test files.`

## References

- [Frontmatter fields and platform notes](references/frontmatter.md): read it when you are unsure which fields are allowed or how a platform treats them.
