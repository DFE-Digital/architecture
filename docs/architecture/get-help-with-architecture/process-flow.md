# Get help with architecture: process flow

> Prototype recovered from the retired DfE Architecture site (originally `profession/get-help-with-architecture-flow`, last reviewed 2023-02-15).
> It shows the steps involved in securing architecture support for a project, and was intended to be tested with the actors involved and then refined.
> Comments to the architecture profession mailbox: <architecture.profession@education.gov.uk>

```mermaid
graph TD
    A(fa:fa-user Requestor) -->|Define the need and raise| B(fa:fa-handshake DDT Request)
    B --> C{Is this an architecture need?}
    C -.-> |Seek advice| D(fa:fa-users Profession)
    D -.-> C
    C --> |No: help define the need| B
    C --> |Yes|E{Portfolio fit?}
    E --> |Yes: small request| F(fa:fa-briefcase Portfolio)
    E --> |Yes: large request, raise canvas| G(fa:fa-road Roadmap)
    E --> |No: raise for demand triage| H(fa:fa-exclamation-triangle Demand Triage)
    F --> |Confirm support, agree SoW| A
    G --> I{Prioritised?}
    I --> |Yes| F
    I --> |No| B
    B --> |Unable to meet demand| A
    F -.-> |Capacity issues: seek advice| H
    H -.-> F
    H --> J(Establish portfolio and prioritisation)
    J --> |Confirm position|F
```

## Useful links

- [DDT Requests](https://educationgovuk.sharepoint.com/:u:/r/sites/lvewp00259/SitePages/Get-help-with-DDT-tasks-and-projects.aspx)
- [Architecture guidance](https://deliver-good-services.education.gov.uk/collection/architecture)
