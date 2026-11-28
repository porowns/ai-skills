---
id: coding/change/no-breaking-api-changes
title: Don't break existing clients of an API
domain: coding
origin: source
sources: [google-aip-180]
enforce: skill
skills: [coding-changing-safely]
hooks: []
updated: 2026-11-28
---

**Rule:** Within a published API version, only add; never remove or rename fields, change their types or change default behaviour, and put breaking changes in a new version.

**Why:** You can't upgrade code you don't own. A removed field or a changed default breaks existing clients the moment you deploy, often in ways they only find in production.

**When not:** Internal interfaces whose callers you can change in the same commit.

**Example:**

```
Wrong:  rename `amount` to `total` in v1.
Right:  add `total` alongside `amount` in v1, mark `amount` deprecated, remove it in v2.
```

**Notes:** Source: google-aip-180: whole document.
