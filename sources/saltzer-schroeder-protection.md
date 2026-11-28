---
title: "The Protection of Information in Computer Systems"
author: "Jerome H. Saltzer and Michael D. Schroeder"
year: 1975
type: article
slug: saltzer-schroeder-protection
status: digested
learnings: [coding/agents/unanswered-approval-means-no]
---

# The Protection of Information in Computer Systems: digest

## Why this source

The source of the classic security design principles (least privilege, fail-safe defaults, economy of mechanism). Still widely cited.

## Overview

- Published in Proceedings of the IEEE.
- Lists eight design principles for protection mechanisms.
- Fail-safe defaults: decide access on explicit permission, so that a mistake denies access rather than granting it.

## Learnings extracted

| Learning | Location | Notes |
|---|---|---|
| `coding/agents/unanswered-approval-means-no` | design principles: fail-safe defaults | |

## Disagreements and caveats

- Written about access control. This library applies fail-safe defaults to approval steps by analogy.
- Not checked against the text in this pass. The summary and locations are from general knowledge of the work; verify them before relying on a specific chapter.

## Not extracted

- Hardware protection mechanisms and capability systems.
