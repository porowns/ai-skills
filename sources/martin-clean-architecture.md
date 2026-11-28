---
title: "Clean Architecture: A Craftsman's Guide to Software Structure and Design"
author: "Robert C. Martin"
year: 2017
type: book
slug: martin-clean-architecture
status: digested
learnings: [coding/design/no-dependency-cycles]
---

# Clean Architecture: A Craftsman's Guide to Software Structure and Design: digest

## Why this source

A widely read book on structuring software around stable abstractions. The component principles are its most transferable part.

## Overview

- Programming paradigms, SOLID principles, component principles, architecture.
- Component coupling: the Acyclic Dependencies Principle, Stable Dependencies and Stable Abstractions principles.
- The dependency rule: source dependencies point inward toward policy.

## Learnings extracted

| Learning | Location | Notes |
|---|---|---|
| `coding/design/no-dependency-cycles` | Acyclic Dependencies Principle, component coupling chapter | |

## Disagreements and caveats

- Much of the book argues for a particular layered style; this library takes only the acyclic-dependency rule, which is uncontroversial.
- Not checked against the text in this pass. The summary and locations are from general knowledge of the work; verify them before relying on a specific chapter.

## Not extracted

- The layered "clean architecture" diagram itself: one style among several.
