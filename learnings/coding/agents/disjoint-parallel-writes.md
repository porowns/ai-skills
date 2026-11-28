---
id: coding/agents/disjoint-parallel-writes
title: Run agents in parallel only when their writes don't overlap
domain: coding
origin: source
sources: [bernstein-parallel-processing, cognition-dont-build-multi-agents]
enforce: skill
skills: [coding-orchestrating-agents]
hooks: []
updated: 2026-11-28
---

**Rule:** Run two agents or tasks at the same time only if neither writes anything the other reads or writes; otherwise run them one after the other.

**Why:** Two tasks can safely run in parallel when the outputs of each are disjoint from the inputs and outputs of the other. Agents add a second hazard: each one makes unstated choices while it works, so two agents editing related files drift apart even without a literal conflict. Reads never conflict, so research and review can always fan out.

**When not:** Agents that write to separate scratch outputs which a later step merges by design. Each agent works in its own isolated copy (a separate branch or worktree) and a person reviews the merge.

**Example:**

```
Safe in parallel:   agent A reads src/orders/, agent B reads src/billing/, both write findings to their own report.
Run in sequence:    agent A renames Order.total, agent B adds a caller of Order.total.
```

**Notes:** Source: bernstein-parallel-processing: the three conditions; cognition-dont-build-multi-agents: principle 2. The formal conditions date from 1966. The agent-specific point about implicit decisions is from Cognition (2025).
