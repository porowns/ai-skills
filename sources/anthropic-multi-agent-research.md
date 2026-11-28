---
title: "How we built our multi-agent research system"
author: "Jeremy Hadfield, Barry Zhang, Kenneth Lien, Florian Scholz, Jeremy Fox, Daniel Ford (Anthropic)"
year: 2025
type: article
slug: anthropic-multi-agent-research
status: digested
learnings: [coding/agents/self-contained-brief]
---

# How we built our multi-agent research system: digest

## Why this source

An engineering report on an orchestrator that delegates research to parallel subagents. Useful because it reports what went wrong, not just the design.

## Overview

- An orchestrator plans and spawns subagents that search in parallel.
- Section on teaching the orchestrator to delegate: each subagent needs an objective, an output format, guidance on tools and sources, and clear task boundaries.
- Short, vague briefs caused duplicated work, gaps and misread tasks.

## Learnings extracted

| Learning | Location | Notes |
|---|---|---|
| `coding/agents/self-contained-brief` | "Teach the orchestrator how to delegate" | |

## Disagreements and caveats

- Results are for read-heavy research, where parallel work doesn't conflict. They don't show that parallel agents that write code work as well.

## Not extracted

- Prompting and evaluation details specific to that product.
