---
id: meta/privacy/generalize-before-publishing
title: Generalize lessons from private work before publishing
domain: meta
origin: experience
sources: []
enforce: check
skills: [meta-generalizing-learnings]
hooks: []
updated: 2026-11-28
---

**Rule:** Before a lesson from a job, client or private project enters a public library, restate it as a principle that holds in unrelated contexts. Remove every name, path, number, story detail and code fragment that could identify where it came from.

**Why:** A public repo is permanent and searchable, and git history keeps deleted text. Identifying details can breach confidentiality and reveal internal systems, and they add nothing to a general principle.

**When not:** If the lesson only makes sense with the private context, it isn't general. Keep it in that project's own `PROJECT.md` or `AGENTS.md`.

**Example:**

```
Before: "Our payroll-sync job at <company> double-charged users because the retry hit /v2/charge without an idempotency key."
After:  "Make every retried side-effecting call idempotent (send an idempotency key) so that retries cannot duplicate the effect."
```
