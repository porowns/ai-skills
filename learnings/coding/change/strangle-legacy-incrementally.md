---
id: coding/change/strangle-legacy-incrementally
title: Replace a legacy system piece by piece
domain: coding
origin: source
sources: [fowler-strangler-fig, newman-monolith-to-microservices]
enforce: skill
skills: [coding-changing-safely]
hooks: []
updated: 2026-11-28
---

**Rule:** Replace a legacy system gradually: route one piece of behaviour at a time to the new code, leave the rest on the old system, and retire the old path only after the new one has proven itself.

**Why:** A full rewrite delivers nothing until the end and fails all at once. Moving one slice at a time delivers value early, keeps each step small enough to roll back, and lets you learn what the old system really did.

**When not:** Small systems that can be rewritten and verified in one short step.

**Example:**

```
Week 1: proxy sends /invoices/export to the new service, everything else to the monolith.
Week 3: /invoices/* moves. Week 6: remove the old invoice code.
```

**Notes:** Source: fowler-strangler-fig: whole post; newman-monolith-to-microservices: Ch. 3, strangler fig pattern.
