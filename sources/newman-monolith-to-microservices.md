---
title: "Monolith to Microservices"
author: "Sam Newman"
year: 2019
type: book
slug: newman-monolith-to-microservices
status: digested
learnings: [coding/change/strangle-legacy-incrementally, coding/change/parallel-run-before-cutover]
---

# Monolith to Microservices: digest

## Why this source

A practical book on incremental migration patterns, useful well beyond microservices.

## Overview

- Ch. 1-2: whether and how to plan a migration.
- Ch. 3: splitting the monolith, including the strangler fig, branch by abstraction and parallel run.
- Ch. 4: splitting the database.
- Ch. 5: growing pains.

## Learnings extracted

| Learning | Location | Notes |
|---|---|---|
| `coding/change/strangle-legacy-incrementally` | Ch. 3, strangler fig pattern | |
| `coding/change/parallel-run-before-cutover` | Ch. 3, parallel run pattern | |

## Disagreements and caveats

- Not checked against the text in this pass. The summary and locations are from general knowledge of the work; verify them before relying on a specific chapter.

## Not extracted

- Database splitting and contract testing: too specialized for a base skill.
