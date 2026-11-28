---
id: coding/resilience/backoff-with-jitter
title: Retry with capped exponential backoff and jitter
domain: coding
origin: source
sources: [brooker-timeouts-retries-backoff]
enforce: skill
skills: [coding-designing-systems]
hooks: []
updated: 2026-11-28
---

**Rule:** When retrying a failed call, wait an exponentially growing, randomized delay, cap the number of retries and retry only operations that are safe to repeat.

**Why:** Clients that retry on the same schedule hit the service again in synchronized waves; randomness spreads them out. Retries also multiply load across layers, so an uncapped retry policy can keep an overloaded service from recovering.

**When not:** Errors that won't succeed on retry (validation failures, permission denied). Fail fast on those.

**Example:**

```
delay = random(0, min(cap, base * 2 ** attempt))
max 3 attempts; only for GET and requests with an idempotency key.
```

**Notes:** Source: brooker-timeouts-retries-backoff: backoff, jitter and retry limits sections.
