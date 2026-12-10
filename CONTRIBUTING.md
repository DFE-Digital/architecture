# Contributing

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

Issues are used by the DfE Architecture Community project. Please don't close or repurpose them as part of docs changes.
