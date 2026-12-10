# Contributing

## ADR or standard?

This repo holds ADRs, not standards. Published standards live at <https://standards.education.gov.uk/standards>.

| | Standard | ADR |
|---|---|---|
| Answers | What must teams do or use? | Why did we choose this, over what, and what follows? |
| Nature | A maintained rule with an owner and ID | A point-in-time decision record |
| Changes | Edited as the rule changes | Immutable once accepted; superseded by a new ADR |
| Contains | Requirements, scope, exceptions | Context, options, trade-offs, consequences |

Rule of thumb: if teams must comply with it, it's a standard. If the reasoning is worth keeping, write an ADR. The two coexist: the standard states the rule and the ADR records why.

Write an ADR for:

- the reasoning behind an existing standard
- a decision with real trade-offs between options
- an approved exception to a standard, with an expiry or review date
- a strategic or directional choice that isn't yet a rule
- a decision that comes before a standard (the standard can follow)

Don't copy requirements into an ADR. Link to the standard by ID in **More Information**, and ask the standard's owner to link back to the ADR.

## Proposing an ADR

1. Copy [`docs/adr/adr-template.md`](docs/adr/adr-template.md) to `docs/adr/NNNN-short-title.md`, using the next free number.
2. Set `status: proposed`, fill in the template and open a pull request.
3. Discuss on the pull request. When agreed, set `status: accepted` and merge.
4. Never edit the substance of an accepted ADR. Supersede it with a new ADR: give the new ADR `supersedes: ADR-NNNN` in its front matter, and set the old one's status to `superseded by ADR-MMMM`.
5. Run `python .github/scripts/adr_index.py` to update the index in [`docs/adr/README.md`](docs/adr/README.md). Superseded ADRs move to their own table with a link to the replacement. CI checks the index is up to date and that superseding links are consistent in both directions.

## Other architecture docs

Add Markdown, diagrams-as-code (for example Mermaid or PlantUML) and similar files under `docs/architecture`.
Avoid binary Office files; prefer text formats that review well in a pull request.

## Issues

Issues are used by the [DfE Architecture Community project](https://github.com/orgs/DFE-Digital/projects/115). Please don't close or repurpose them as part of docs changes.
