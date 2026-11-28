---
id: coding/design/no-dependency-cycles
title: Allow no cycles between modules
domain: coding
origin: source
sources: [martin-clean-architecture]
enforce: check
skills: [coding-designing-systems]
hooks: []
updated: 2026-11-28
---

**Rule:** Keep the dependency graph between modules or packages free of cycles; break any cycle by moving the shared piece out or inverting one dependency.

**Why:** Modules in a cycle can't be built, tested, released or understood separately; a change in one can break all of them. An acyclic graph has a clear order, so each piece can change without dragging the rest along.

**When not:** Within a single small module, internal cycles between classes matter less. The rule is about the boundaries between units you build or release separately.

**Example:**

```
orders -> billing -> orders  (cycle)
Fix: move the shared Money type into a new `money` package; both depend on it, neither on each other.
```

**Notes:** Source: martin-clean-architecture: Acyclic Dependencies Principle, component coupling chapter. Enforce it with a dependency checker in CI (see coding/design/enforce-architecture-in-ci).
