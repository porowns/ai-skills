---
title: "LLM provider documentation on model versions"
author: "Anthropic; OpenAI"
year: 2026
type: docs
slug: llm-provider-model-versioning
status: digested
learnings: [coding/llm/pin-model-ids]
---

# LLM provider documentation on model versions: digest

## Why this source

Primary documentation on how model IDs, snapshots and deprecations work. Changes often.

## Overview

- Anthropic: each model ID names a pinned version that doesn't change; new versions ship under new IDs.
- OpenAI: snapshots lock a specific model version so behaviour stays consistent; the deprecations page advises testing representative requests on a replacement before switching.
- Both retire old snapshots on a published schedule.

## Learnings extracted

| Learning | Location | Notes |
|---|---|---|
| `coding/llm/pin-model-ids` | Anthropic model IDs page; OpenAI snapshots and deprecations pages | |

## Disagreements and caveats

- Neither page states the pinning advice as a rule for production apps; it follows from what they describe. Recheck these pages: they move.

## Not extracted

- Pricing and model catalogs.
