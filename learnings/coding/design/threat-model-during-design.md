---
id: coding/design/threat-model-during-design
title: Threat-model during design
domain: coding
origin: source
sources: [shostack-threat-modeling]
enforce: skill
skills: [coding-designing-systems]
hooks: []
updated: 2026-11-28
---

**Rule:** While designing a feature that handles untrusted input, money or personal data, ask what you're building, what can go wrong, what you'll do about it and whether you did a good job, before writing the code.

**Why:** Security problems found in design are fixed by changing a diagram; found after release, they need patches, migrations and disclosure. Four simple questions are enough for most features and don't need a security specialist.

**When not:** Purely internal refactors with no change to inputs, trust boundaries or data handled.

**Example:**

```
Feature: users upload profile images.
What can go wrong: oversized files, files that aren't images, path tricks in names.
Response: size limit, content-type sniffing, generated storage names.
```

**Notes:** Source: shostack-threat-modeling: the four-question framework.
