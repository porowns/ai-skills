---
name: coding-reviewing-code
description: Review code changes, and prepare changes for review, so that review finds real problems without stalling work. Covers when to approve, how to mark optional comments, and sizing changes. Use when reviewing a pull request or diff, writing review comments, deciding whether to approve, or splitting work into reviewable changes before asking for review.
license: MIT
metadata:
  version: "0.1.0"
  learnings: "coding/review/approve-when-health-improves, coding/review/label-optional-comments, coding/review/keep-changes-small"
  updated: "2026-11-28"
---

# Reviewing Code

> **Project overlay:** If a `PROJECT.md` file exists in this skill's folder, read it before applying this skill. It holds the consuming repository's own conventions and learnings. Where it conflicts with this base skill, `PROJECT.md` wins.
>
> **Background:** If `references/learnings/` exists, it holds the atomic learnings behind these rules. Open one when you need its reasoning, an exception, or an example.

## When to apply

- Reviewing someone else's change, or your own before asking for review.
- Splitting a piece of work into changes.
- **Not** for designing a system before code exists. Use `coding-designing-systems`.

## Principles

1. **Small changes get better reviews.** The more files a change touches, the less useful its review comments tend to be. Split work so each change does one thing: schema, then backfill, then switch. Keep mechanical changes (renames, formatting) apart from logic changes, and say which is which.
2. **Approve once the code is better, not perfect.** If the change clearly improves the code's overall health, approve it, even if you'd have written it differently. Don't approve a change that makes the code worse or adds something nobody wants, however polished.
3. **Say which comments are required.** Unlabelled comments mean "must fix". Prefix the rest with `Nit:` (polish), `Optional:` (worth considering) or `FYI:` (no action needed). Authors then spend their time on what matters.

## Process

1. Check the size first. If the change mixes unrelated work or is too large to read properly, ask for it to be split before reviewing details.
2. Read for correctness and design before style.
3. Write each comment with the location and the problem, and label the ones that don't block.
4. Decide: approve if the change improves code health and has no unlabelled comments left open; otherwise request changes and name what's blocking.

## Checklist

- [ ] The change does one thing, or its parts are clearly separated.
- [ ] Every non-blocking comment is labelled.
- [ ] Approval (or not) rests on whether code health improves, not on personal preference.

## Example

```
src/billing/charge.py:42  Retries here aren't idempotent; a timeout can charge twice. Add an idempotency key.
Nit: `amt` -> `amount` for consistency with the rest of the file.
FYI: utils/retry.py already has a backoff helper.
```
Verdict: request changes. One blocking comment (line 42).
