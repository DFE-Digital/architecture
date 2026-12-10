---
status: "accepted"
date: 2026-12-10
decision-makers: DfE Architecture
---

# Use Markdown Architectural Decision Records

## Context and Problem Statement

Architecture guidance has moved to the Deliver good services site. This repository now needs a lightweight, reviewable way to record significant architecture decisions alongside their rationale.

## Considered Options

* MADR (Markdown Architectural Decision Records)
* Nygard-style ADRs
* Decisions recorded outside the repository (wiki or documents)

## Decision Outcome

Chosen option: "MADR", because it is a widely used, well-documented Markdown format with a clear structure for options and consequences, and records decisions in version control with review via pull requests.

### Consequences

* Good, because decisions are versioned, searchable and reviewed like code.
* Good, because the template makes options and trade-offs explicit.
* Bad, because contributors need to follow the process and keep the index in `docs/adr/README.md` up to date.
