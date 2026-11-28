---
name: coding-building-llm-features
description: Build application features that call large language models without exposing data to prompt injection or letting model upgrades silently change behaviour. Use when adding an LLM call, agent or tool use to an application, giving a model access to data, documents, email or the web, choosing which model ID to reference, or upgrading to a new model version.
license: MIT
metadata:
  version: "0.1.0"
  learnings: "coding/llm/untrusted-model-input, coding/llm/pin-model-ids"
  updated: "2026-11-28"
---

# Building LLM Features

> **Project overlay:** If a `PROJECT.md` file exists in this skill's folder, read it before applying this skill. It holds the consuming repository's own conventions and learnings. Where it conflicts with this base skill, `PROJECT.md` wins.
>
> **Background:** If `references/learnings/` exists, it holds the atomic learnings behind these rules. Open one when you need its reasoning, an exception, or an example.

## When to apply

- Adding a model call, an agent or tool use to an application.
- Changing what data or tools a model can reach.
- Changing which model version the application uses.
- **Not** for using an AI coding assistant on your own code. This is about features you ship.

## Principles

1. **Anything the model reads from outside is untrusted.** Web pages, emails, uploaded files and tool results can carry instructions that steer the model, and no filter reliably removes them. Design as if some will get through: give the model the least access it needs, mark external content clearly, and require a person to approve high-risk actions.
2. **Never combine all three.** An agent that can read private data, sees untrusted content and can send data out (email, HTTP requests, links it renders) can be tricked into leaking that data. Remove at least one of the three, or put a person in front of the outbound step.
3. **Pin the model, test the upgrade.** Reference an exact model snapshot ID, not a moving alias, so behaviour doesn't change under you. Before switching to a new model, run your evaluation cases or representative requests against it. Pinned snapshots are still retired on a schedule, so watch deprecation notices.

## Process

1. List what the model can read (sources, marking which are untrusted) and what it can do (tools, outbound channels).
2. If private data, untrusted content and an outbound channel all appear, remove one or add human approval.
3. Cut tool access to the minimum.
4. Put the model ID in one place, pinned. Keep a small set of evaluation cases to rerun on any model change.

## Checklist

- [ ] Untrusted inputs are identified and marked.
- [ ] No agent combines private data, untrusted content and an outbound channel without human approval.
- [ ] Tools and data access are the minimum needed.
- [ ] The model ID is an exact snapshot, and upgrades run the evaluation cases first.
