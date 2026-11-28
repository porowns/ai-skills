---
title: "Context Rot: How Increasing Input Tokens Impacts LLM Performance"
author: "Kelly Hong, Anton Troynikov, Jeff Huber (Chroma)"
year: 2025
type: article
slug: chroma-context-rot
status: digested
learnings: [coding/agents/small-focused-context]
---

# Context Rot: How Increasing Input Tokens Impacts LLM Performance: digest

## Why this source

A technical report testing 18 models on deliberately simple tasks while varying only input length.

## Overview

- Needle-in-a-haystack variants, a long-memory benchmark and a word-replication task.
- Performance becomes less reliable as input grows, even when the task stays simple.
- Focused inputs of a few hundred tokens beat full inputs of over 100k tokens on the same questions.

## Learnings extracted

| Learning | Location | Notes |
|---|---|---|
| `coding/agents/small-focused-context` | results across 18 models | |

## Disagreements and caveats

- It gives no single threshold where quality falls off. Claims elsewhere of a fixed percentage of the context window are not supported by it.

## Not extracted

- Per-model rankings: they will date quickly.
