---
id: coding/agents/unanswered-approval-means-no
title: An approval nobody answered means no
domain: coding
origin: source
sources: [saltzer-schroeder-protection]
enforce: skill
skills: [coding-orchestrating-agents]
hooks: []
updated: 2026-11-28
---

**Rule:** When a step needs human approval and none arrives, stop and wait or report; never treat silence or a timeout as approval.

**Why:** Fail-safe defaults: base the decision to proceed on an explicit yes, not on the absence of a no. If the default is to proceed, a missed message or an absent reviewer silently ships the change; if the default is to stop, the worst case is a delay that someone notices.

**When not:** Steps the user has explicitly pre-approved for this session or this kind of change. Those aren't waiting for approval at all.

**Example:**

```
Deploy approval requested at 10:00; no reply by end of day.
Wrong:  "No objections received, deploying."
Right:  "Deploy still waiting for approval. Nothing has been released."
```

**Notes:** Source: saltzer-schroeder-protection: design principles: fail-safe defaults. Saltzer and Schroeder wrote about access control. Applying the principle to approval steps is an analogy, but a close one.
