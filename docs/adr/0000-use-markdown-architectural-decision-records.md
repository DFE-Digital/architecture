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
* Good, because the index in `docs/adr/README.md` is generated from each ADR's front matter, so it can't drift from the ADRs themselves.
* Good, because markdown lint and link checks run on every docs pull request.
* Bad, because contributors must run `python .github/scripts/adr_index.py` (Python 3 required) and commit the result before pushing.

### Confirmation

The `docs.yml` workflow fails a pull request if the ADR index is out of date (`python .github/scripts/adr_index.py --check`), or if markdown lint or link checks fail. Pull requests require review through `CODEOWNERS` and branch protection.

### Process

1. Copy `adr-template.md` to `NNNN-short-title.md` using the next free number, with `status: proposed`.
2. Run `python .github/scripts/adr_index.py` and commit the updated index with the ADR.
3. Open a pull request and discuss it there.
4. Before merging, set `status: accepted` and the final date, then regenerate the index.
5. Never change the substance of an accepted ADR. Supersede it with a new ADR that has `supersedes: ADR-NNNN` in its front matter, set the old status to `superseded by ADR-MMMM`, and regenerate the index. CI checks the links in both directions.
