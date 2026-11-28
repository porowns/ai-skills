---
title: "Analysis of Programs for Parallel Processing"
author: "A. J. Bernstein"
year: 1966
type: article
slug: bernstein-parallel-processing
status: digested
learnings: [coding/agents/disjoint-parallel-writes]
---

# Analysis of Programs for Parallel Processing: digest

## Why this source

The classic statement of when two program segments can run in parallel. Old, short and still the cleanest way to think about safe concurrency, including concurrency between agents.

## Overview

- Published in IEEE Transactions on Electronic Computers.
- Defines each segment by the memory it reads (inputs) and writes (outputs).
- Two segments can run in parallel when neither writes what the other reads, and they don't write the same locations.

## Learnings extracted

| Learning | Location | Notes |
|---|---|---|
| `coding/agents/disjoint-parallel-writes` | the three conditions | |

## Disagreements and caveats

- Written for program segments sharing memory. Applying it to agents sharing a repository is an analogy; agents also conflict through unstated decisions, which Bernstein's conditions don't cover (see the Cognition source).
- Not checked against the text in this pass. The summary and locations are from general knowledge of the work; verify them before relying on a specific chapter.

## Not extracted

- The formal treatment of scheduling and program graphs.
