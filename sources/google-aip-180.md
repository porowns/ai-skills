---
title: "AIP-180: Backwards compatibility"  # privacy:allow (public Google API standard)
author: "Google API Improvement Proposals"
year: 2019
type: standard
slug: google-aip-180
status: digested
learnings: [coding/change/no-breaking-api-changes]
---

# AIP-180: Backwards compatibility: digest <!-- privacy:allow -->

## Why this source

Google's published rules for what counts as a breaking API change.

## Overview

- Within a major version, existing clients must keep working.
- Lists breaking changes: removing or renaming components, changing types, changing defaults, changing resource names.
- Adding is generally allowed, with caveats such as no new required fields.

## Learnings extracted

| Learning | Location | Notes |
|---|---|---|
| `coding/change/no-breaking-api-changes` | whole document | |

## Disagreements and caveats

- Written for Google's API style; the principle is general, some specifics aren't.

## Not extracted

- Proto-specific rules.
