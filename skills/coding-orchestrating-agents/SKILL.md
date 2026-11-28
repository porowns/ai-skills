---
name: coding-orchestrating-agents
description: Split work across subagents safely and keep humans in control of approvals. Covers when tasks may run in parallel, how to brief a fresh subagent, how much context to give it, and how to treat approval steps. Use when delegating to subagents or parallel agents, planning a multi-agent workflow, writing a task brief for another agent, or deciding whether a step needs human sign-off.
license: MIT
metadata:
  version: "0.1.0"
  learnings: "coding/agents/disjoint-parallel-writes, coding/agents/self-contained-brief, coding/agents/small-focused-context, coding/agents/unanswered-approval-means-no, coding/delivery/automated-checks-over-sign-off"
  updated: "2026-11-28"
---

# Orchestrating Agents

> **Project overlay:** If a `PROJECT.md` file exists in this skill's folder, read it before applying this skill. It holds the consuming repository's own conventions and learnings. Where it conflicts with this base skill, `PROJECT.md` wins.
>
> **Background:** If `references/learnings/` exists, it holds the atomic learnings behind these rules. Open one when you need its reasoning, an exception, or an example.

## When to apply

- You're about to hand work to one or more subagents, or run tasks in parallel.
- You're designing a workflow where agents and people pass work between them.
- **Not** for a quick lookup you can do yourself in a few steps. Delegating costs a brief, and the handoff loses detail.

## Principles

1. **Parallel reads, sequential writes.** Research, search and review can always fan out. Run writing tasks in parallel only when no task writes anything another reads or writes. Overlapping writes lose work, and agents working on related files also drift apart through choices neither wrote down. When in doubt, run them in sequence.
2. **Brief a fresh agent as if it knows nothing.** It does. Give it the objective, the decisions already made, the files it may change (everything else is read-only), the output you expect and when to stop. A short, vague brief leads to duplicated work, gaps and decisions remade differently. An agent that inherits your full context needs only a short directive.
3. **Less context, better answers.** Pass the files and facts the task needs, not everything you have. Accuracy drops as input grows, and material in the middle of a long input is used least. If a task needs a lot of material, put the most important part first or last.
4. **Silence is not approval.** When a step waits on a person and no answer comes, stop and report that it's waiting. Never proceed on a timeout.
5. **Few, sharp human approvals; automate the rest.** Extra sign-off steps slow work without making changes safer. Add an automated check or a peer review instead. Keep human approval for the actions that are irreversible or high-stakes, and make each one clear about what is being approved.

## Process

1. List the subtasks. Mark each as read-only or writing, and note which files each writes.
2. Group them: read-only tasks in parallel; writing tasks in parallel only if their file sets are disjoint; the rest in order.
3. Write each brief (objective, decisions made, owned files, output format, stop condition), with only the context that task needs.
4. Mark which steps need a human decision. For each, state exactly what is being approved, and wait for an explicit yes.
5. When results come back, check them against the brief before building on them. A subagent's summary can be confidently wrong.

## Checklist

- [ ] No two parallel tasks write the same file, or anything the other reads.
- [ ] Every brief to a fresh agent states its objective, prior decisions, owned files, output and stop condition.
- [ ] Each agent got only the context its task needs.
- [ ] No step proceeds without the approval it waits for.
- [ ] Each human approval step guards something irreversible or high-stakes; the rest are automated checks.

## Example

Don't: spawn three agents with "fix the failing tests" and let them edit the same module.

Do: one agent reads the failures and groups them by cause (read-only). Then one agent per group, each owning a disjoint set of files, with a brief naming the cause, the files and "stop when tests/x pass".
