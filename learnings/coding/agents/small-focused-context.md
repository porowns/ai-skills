---
id: coding/agents/small-focused-context
title: Give each agent only the context its task needs
domain: coding
origin: source
sources: [liu-lost-in-the-middle, chroma-context-rot]
enforce: skill
skills: [coding-orchestrating-agents]
hooks: []
updated: 2026-11-28
---

**Rule:** Keep each agent's context short and relevant: pass the files and facts its task needs, not everything you have.

**Why:** Model accuracy drops as input grows, even on simple tasks, and information buried in the middle of a long context is used less reliably than information at the start or end. A short, focused context is cheaper and gets better answers.

**When not:** Tasks that genuinely need a whole document or codebase at once, such as a cross-file consistency check. There, put the most important material first or last.

**Example:**

```
Instead of pasting the whole 40-file module into a reviewer's prompt, pass the diff, the two files it touches and the interface they implement.
```

**Notes:** Source: liu-lost-in-the-middle: multi-document QA results; chroma-context-rot: results across 18 models. Neither source gives a single token threshold where quality falls off; the effect varies by model and task. Treat any specific number as folklore.
