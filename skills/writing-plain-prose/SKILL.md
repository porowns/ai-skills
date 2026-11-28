---
name: writing-plain-prose
description: Write plain, clear expository prose - reports, summaries, documentation, commit messages, review comments and explanations - for a reader who lacks your context. Use when writing or editing non-fiction text for someone else to read and act on, tightening a draft, or explaining technical work to a reader outside it.
license: MIT
metadata:
  version: "0.1.0"
  learnings: "writing/plain/explain-what-reader-lacks, writing/plain/omit-needless-words, writing/plain/concrete-specific-language, writing/plain/everyday-words"
  updated: "2026-11-28"
---

# Writing Plain Prose

> **Project overlay:** If a `PROJECT.md` file exists in this skill's folder, read it before applying this skill. It holds the consuming repository's own conventions and learnings. Where it conflicts with this base skill, `PROJECT.md` wins.
>
> **Background:** If `references/learnings/` exists, it holds the atomic learnings behind these rules. Open one when you need its reasoning, an exception, or an example.

## When to apply

- Writing something another person will read and act on: a report, summary, doc, commit message, comment or explanation.
- Editing a draft that feels long or vague.
- **Not** for fiction, where voice and rhythm may call for different choices.

## Principles

1. **Write for the reader who wasn't there.** You can't easily un-know what you know, so you skip steps and use private shorthand without noticing. Define terms, spell out abbreviations, and give an example. Assume less than feels necessary.
2. **Be specific.** Prefer the number, the name and the example to the general claim. "Median load fell from 2.4 s to 0.9 s" can be checked; "performance improved significantly" can't.
3. **Use everyday words.** Choose the short, common word over jargon or inflated terms ("use", not "leverage"). Keep a technical term when it's the exact name for the thing, and define it once if the reader may not know it.
4. **Cut what does no work.** Remove padding ("it should be noted that", "in order to") and sentences the meaning doesn't need. Stop before the text becomes cryptic: a missing step is worse than an extra word.

## Process

1. Name the reader and what they already know.
2. Draft.
3. Edit for the reader: undefined terms and skipped steps.
4. Edit for specifics: replace vague claims with numbers, names or examples.
5. Edit for length: cut padding, then swap inflated words for plain ones.

## Checklist

- [ ] A reader without your context could follow it.
- [ ] Claims are specific enough to check.
- [ ] No jargon where an everyday word works.
- [ ] No padding phrases or sentences that add nothing.

## Example

Before: "It should be noted that we leveraged the caching layer in order to facilitate a significant reduction in latency."

After: "We cached the product list, which cut median response time from 800 ms to 120 ms."
