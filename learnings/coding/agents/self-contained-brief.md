---
id: coding/agents/self-contained-brief
title: Give a fresh subagent a brief that stands on its own
domain: coding
origin: source
sources: [anthropic-multi-agent-research, cognition-dont-build-multi-agents]
enforce: skill
skills: [coding-orchestrating-agents]
hooks: []
updated: 2026-11-28
---

**Rule:** When you hand work to a subagent that doesn't share your context, write a brief with the objective, the decisions already made, the files it may change, the expected output format and when to stop.

**Why:** A fresh subagent knows only what the brief says. Short briefs led to subagents misreading the task, duplicating each other's work or leaving gaps. Decisions you made earlier are invisible to it unless you write them down, so it will remake them, often differently.

**When not:** A forked agent that inherits your full context needs only a short directive. A one-line lookup ("find where X is defined") doesn't need the full structure.

**Example:**

```
Objective: add a `currency` field to Invoice and thread it through the API.
Already decided: ISO 4217 codes as strings; default "USD" for old rows.
You may change: src/invoice/*, migrations/. Everything else is read-only.
Return: a summary of changed files and any open questions.
Stop when: tests in tests/invoice pass.
```

**Notes:** Source: anthropic-multi-agent-research: "Teach the orchestrator how to delegate"; cognition-dont-build-multi-agents: principle 1.
