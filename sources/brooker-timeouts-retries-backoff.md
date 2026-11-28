---
title: "Timeouts, retries, and backoff with jitter"
author: "Marc Brooker (Amazon Builders' Library)"
year: 2019
type: article
slug: brooker-timeouts-retries-backoff
status: digested
learnings: [coding/resilience/backoff-with-jitter]
---

# Timeouts, retries, and backoff with jitter: digest

## Why this source

A clear engineering article from a large cloud provider on retry behaviour under load.

## Overview

- Timeouts and how to set them.
- Retries amplify load across layers (three retries at five layers can multiply load hundreds of times).
- Exponential backoff plus jitter spreads retries out; cap retries and use a local retry budget.
- Retry only idempotent operations.

## Learnings extracted

| Learning | Location | Notes |
|---|---|---|
| `coding/resilience/backoff-with-jitter` | backoff, jitter and retry limits sections | |

## Disagreements and caveats

None noted.

## Not extracted

- Timeout-selection details.
