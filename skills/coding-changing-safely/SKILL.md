---
name: coding-changing-safely
description: Ship risky changes and migrations so that problems are small, visible and reversible - incremental replacement, side-by-side comparison, compatible APIs, rollback, canary releases and kill switches. Use when replacing or migrating a legacy system or component, changing a public API, deploying a risky change, planning a release or rollback, or adding a feature flag.
license: MIT
metadata:
  version: "0.1.0"
  learnings: "coding/change/strangle-legacy-incrementally, coding/change/parallel-run-before-cutover, coding/change/no-breaking-api-changes, coding/release/verify-rollback-before-deploy, coding/release/canary-releases, coding/release/kill-switch-toggles"
  updated: "2026-11-28"
---

# Changing Safely

> **Project overlay:** If a `PROJECT.md` file exists in this skill's folder, read it before applying this skill. It holds the consuming repository's own conventions and learnings. Where it conflicts with this base skill, `PROJECT.md` wins.
>
> **Background:** If `references/learnings/` exists, it holds the atomic learnings behind these rules. Open one when you need its reasoning, an exception, or an example.

## When to apply

- Replacing or migrating a system, component or runtime.
- Changing an API that others call.
- Deploying a change that could break production.
- **Not** for small internal changes with good test coverage and an easy revert. The safeguards here cost time.

## Principles

**Change in slices**

1. **Replace piece by piece.** Route one slice of behaviour at a time to the new code; leave the rest on the old system; remove the old path only after the new one has proven itself. A big-bang rewrite delivers nothing until the end and fails all at once.
2. **Compare before you switch.** For important behaviour, run old and new side by side on the same inputs, keep serving the old result, and switch only when the outputs agree. Real inputs find the cases tests missed. Don't run side effects twice; use a dry-run mode.
3. **Only add within a version.** Never remove or rename fields, change types or change defaults in a published API version. Add the new thing alongside, deprecate the old, and remove it in the next major version.

**Release so you can undo**

4. **Know the way back first.** Before deploying, know how you'll undo it and keep the previous version deployable. If a step can't be undone by redeploying (dropping a column), split it so the irreversible part comes last, after the rest has proven itself.
5. **Release to a few first.** Send a risky change to a small share of traffic, compare its errors and latency with the rest, and widen only if they match.
6. **Keep an off switch.** Put new or non-essential features with uncertain load behind an operational toggle that turns them off without a deploy. Remove short-lived toggles once the feature is stable.

## Process

1. Decide the slices and their order. For each, decide whether it needs a parallel run.
2. Check every API change: additive only within the version?
3. Write down the rollback for each step, and reorder steps so irreversible ones come last.
4. Release behind a toggle where useful, to a canary first, and watch the comparison.
5. Retire the old path and remove short-lived toggles once the new path is stable.

## Checklist

- [ ] The change moves in slices, each small enough to roll back.
- [ ] Important behaviour was compared old-vs-new on real inputs before switching.
- [ ] No breaking change inside a published API version.
- [ ] Every step has a known rollback; irreversible steps come last.
- [ ] Risky changes went to a canary first; risky features have a kill switch.

## Example

Moving tax calculation to a new engine:
1. Run both engines for a week; serve the old result; log differences over one cent.
2. Fix the differences. Switch 5% of traffic, behind a `new_tax_engine` toggle.
3. Widen to 100%. Keep the old engine deployable for two more weeks, then delete it and the toggle.
