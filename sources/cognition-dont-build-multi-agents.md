---
title: "Don't Build Multi-Agents"
author: "Walden Yan (Cognition)"
year: 2025
type: article
slug: cognition-dont-build-multi-agents
status: digested
learnings: [coding/agents/disjoint-parallel-writes, coding/agents/self-contained-brief]
---

# Don't Build Multi-Agents: digest

## Why this source

An argument, from a team building coding agents, about why parallel multi-agent setups fail. It is reasoning and examples, not measurement.

## Overview

- Principle 1: share full context and agent traces with subagents, not just the task.
- Principle 2: actions carry implicit decisions, and conflicting decisions produce bad results.
- Recommends a single-threaded agent by default.

## Learnings extracted

| Learning | Location | Notes |
|---|---|---|
| `coding/agents/disjoint-parallel-writes` | principle 2 | |
| `coding/agents/self-contained-brief` | principle 1 | |

## Disagreements and caveats

- Its default (avoid parallel agents) is stricter than this library's rule, which allows parallel work when writes don't overlap. Anthropic's multi-agent research post reports gains from parallel read-only research, which supports that split.

## Not extracted

- Its recommendation to compress history with a dedicated model: an implementation choice, not a general rule.
