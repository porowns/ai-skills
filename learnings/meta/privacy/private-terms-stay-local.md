---
id: meta/privacy/private-terms-stay-local
title: Keep the list of private terms out of the public repo
domain: meta
origin: experience
sources: []
enforce: check
skills: [meta-generalizing-learnings]
hooks: []
updated: 2026-11-28
---

**Rule:** Keep the names to block (organizations, products, codenames, people, internal hosts) in a git-ignored file on your own machine, and have the validator scan for them.

**Why:** A committed denylist would publish exactly the names it is meant to protect. A local list still lets the validator and the pre-commit hook catch leaks automatically.

**When not:** Generic patterns (emails, private IPs, tokens, internal hostnames) contain no private names, so they can live in the public validator.

**Example:**

```
~/.config/skills-library/private-terms    (one term per line, never committed)
```
