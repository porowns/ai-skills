---
id: coding/llm/pin-model-ids
title: Pin exact model versions and test before changing them
domain: coding
origin: source
sources: [llm-provider-model-versioning]
enforce: skill
skills: [coding-building-llm-features]
hooks: []
updated: 2026-11-28
---

**Rule:** Reference an exact model snapshot ID in production code, and run your evaluation cases against a new model before switching to it.

**Why:** Providers ship new versions under new IDs and let you lock a snapshot so behaviour stays consistent. Switching silently changes outputs your code and users depend on, so test with representative requests first.

**When not:** Throwaway scripts and experiments where you want whatever is newest.

**Example:**

```
MODEL = "provider-model-2026-05-01"   # not "provider-model-latest"
Upgrade: run tests/evals against the new ID, compare, then change this one line.
```

**Notes:** Source: llm-provider-model-versioning: Anthropic model IDs page; OpenAI snapshots and deprecations pages. Pinned snapshots still get retired on the provider's schedule. Track deprecation notices.
