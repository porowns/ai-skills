---
title: "Characteristics of Useful Code Reviews: An Empirical Study at Microsoft"
author: "Amiangshu Bosu, Michaela Greiler, Christian Bird"
year: 2015
type: article
slug: bosu-useful-code-reviews
status: digested
learnings: [coding/review/keep-changes-small]
---

# Characteristics of Useful Code Reviews: An Empirical Study at Microsoft: digest

## Why this source

An empirical study (MSR 2015) of 1.5 million review comments across five projects, with a classifier for useful vs. not useful comments.

## Overview

- Interviews to define what authors find useful.
- A classifier applied at scale.
- A reviewer's share of useful comments rises in their first year, then plateaus.
- Changes touching more files get a lower share of useful comments.

## Learnings extracted

| Learning | Location | Notes |
|---|---|---|
| `coding/review/keep-changes-small` | abstract and results | |

## Disagreements and caveats

- Correlational, from one company. Read from the abstract; the full paper has more nuance.

## Not extracted

- The reviewer-experience finding: true, but not something an agent can act on.
