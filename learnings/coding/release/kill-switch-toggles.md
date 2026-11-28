---
id: coding/release/kill-switch-toggles
title: Put risky features behind a kill switch
domain: coding
origin: source
sources: [hodgson-feature-toggles]
enforce: skill
skills: [coding-changing-safely]
hooks: []
updated: 2026-11-28
---

**Rule:** Put a new or non-essential feature with uncertain performance behind an operational toggle that can turn it off in production without a deploy.

**Why:** Turning a feature off takes seconds; reverting and redeploying takes much longer. Kill switches also let operators shed non-essential work under heavy load instead of letting the whole system degrade.

**When not:** Every toggle is a code path to test and eventually remove. Don't add them to small, low-risk changes, and delete short-lived ones once the feature is stable.

**Example:**

```
if flags.enabled("recommendations_panel"):
    render_recommendations()
# turned off during the evening traffic peak; page still loads
```

**Notes:** Source: hodgson-feature-toggles: "Ops Toggles".
