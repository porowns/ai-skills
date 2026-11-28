---
name: coding-designing-systems
description: Design features and system structure before and alongside code - scope, decision records, failure and threat analysis, module dependencies and resilient calls. Use when writing a design doc or architecture decision record (ADR), planning a feature that is costly to undo, handling untrusted input, money or personal data, structuring modules or packages, or adding retries to calls between services.
license: MIT
metadata:
  version: "0.1.0"
  learnings: "coding/design/state-non-goals, coding/design/run-a-premortem, coding/design/threat-model-during-design, coding/design/record-decisions-as-adrs, coding/design/no-dependency-cycles, coding/design/enforce-architecture-in-ci, coding/resilience/backoff-with-jitter"
  updated: "2026-11-28"
---

# Designing Systems

> **Project overlay:** If a `PROJECT.md` file exists in this skill's folder, read it before applying this skill. It holds the consuming repository's own conventions and learnings. Where it conflicts with this base skill, `PROJECT.md` wins.
>
> **Background:** If `references/learnings/` exists, it holds the atomic learnings behind these rules. Open one when you need its reasoning, an exception, or an example.

## When to apply

- Planning a feature or change that is costly to undo, or that other teams depend on.
- Structuring modules and the dependencies between them.
- Adding calls to other services.
- **Not** for small, reversible changes. Just make them. For rolling out an existing design, use `coding-changing-safely`.

## Principles

**Scope and risk, before code**

1. **Say what's out of scope.** List non-goals: things that could reasonably be goals but deliberately aren't. They stop reviewers judging the design against requirements it never had, and stop implementers building them anyway.
2. **Assume it failed.** For risky work, imagine it's months later and the project failed, list the most plausible reasons, and add a mitigation or a warning sign for the top few. This finds concrete causes that "what could go wrong?" misses.
3. **Threat-model while it's still a diagram.** If the feature handles untrusted input, money or personal data, ask: what are we building, what can go wrong, what will we do about it, did we do a good job? Fixing a design is far cheaper than patching a release.

**Decisions and structure**

4. **Record decisions that are costly to undo.** One short numbered record each: context, decision, status, consequences. When a decision changes, write a new record that supersedes the old one; don't edit history.
5. **No cycles between modules.** Dependencies between separately built or released units form a one-way graph. Break a cycle by moving the shared piece out or inverting one dependency.
6. **Rules that matter go in CI.** Turn important structure rules (no cycles, which layer may import which) into automated checks, so a violation fails in the change that introduces it. Keep rules that need judgment in review.

**Calls between services**

7. **Retry politely.** Use exponential backoff with random jitter, cap the number of retries, and retry only operations that are safe to repeat. Retries multiply load across layers, so unbounded retries can keep a struggling service down.

## Process

1. Write the goals and non-goals in a few lines.
2. For risky work, run the premortem; for sensitive data or untrusted input, the four threat questions. Feed the results into the design.
3. Write a decision record for each choice that is costly to undo.
4. Check the module dependencies for cycles, and add or update CI checks for the rules the design relies on.
5. For each new call to another service, set a timeout and a retry policy.

## Checklist

- [ ] Non-goals are listed.
- [ ] Risky work has a premortem; sensitive features have a threat model.
- [ ] Decisions that are costly to undo have records, and changed decisions supersede old ones.
- [ ] No dependency cycles between modules; key structure rules are checked in CI.
- [ ] Every retry uses capped exponential backoff with jitter, on idempotent operations only.

## Example

```
Goals: users can export invoices as CSV.
Non-goals: PDF export; scheduled exports.
Premortem: "Export timed out for large accounts" -> stream rows; cap at 10,000 per file.
Threats: CSV formula injection -> escape cells starting with = + - @.
ADR 12: Exports are generated synchronously (revisit if p95 > 5 s).
```
