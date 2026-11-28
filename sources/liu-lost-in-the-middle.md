---
title: "Lost in the Middle: How Language Models Use Long Contexts"
author: "Nelson F. Liu et al."
year: 2024
type: article
slug: liu-lost-in-the-middle
status: digested
learnings: [coding/agents/small-focused-context]
---

# Lost in the Middle: How Language Models Use Long Contexts: digest

## Why this source

Peer-reviewed evidence (TACL; preprint 2023) that models use long contexts unevenly.

## Overview

- Multi-document question answering and key-value retrieval tasks.
- Accuracy is highest when the relevant information is at the start or end of the input and drops when it is in the middle.
- Accuracy also falls as more documents are added.

## Learnings extracted

| Learning | Location | Notes |
|---|---|---|
| `coding/agents/small-focused-context` | multi-document QA results | |

## Disagreements and caveats

- Tested models from 2023. Newer models handle long contexts better, but the later Chroma report finds the same general effect.
- Not checked against the text in this pass. The summary and locations are from general knowledge of the work; verify them before relying on a specific chapter.

## Not extracted

- Architecture comparisons between encoder-decoder and decoder-only models.
