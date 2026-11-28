---
id: coding/review/keep-changes-small
title: Keep changes small enough to review well
domain: coding
origin: source
sources: [bosu-useful-code-reviews]
enforce: skill
skills: [coding-reviewing-code]
hooks: []
updated: 2026-11-28
---

**Rule:** Split work into changes that touch few files, because review quality falls as a change grows.

**Why:** In a study of 1.5 million review comments, the more files a change touched, the smaller the share of comments the author found useful. Reviewers skim large changes and comment on surface details.

**When not:** Mechanical changes (a rename, a formatter run) can be large, because nobody needs to review each line. Say so in the description and keep them separate from logic changes.

**Example:**

```
Instead of one change that adds a column, backfills it and switches reads, send three: schema, backfill, switch.
```

**Notes:** Source: bosu-useful-code-reviews: abstract and results. The finding is a correlation from one company's projects.
