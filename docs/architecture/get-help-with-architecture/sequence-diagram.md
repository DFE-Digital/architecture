# Get help with architecture: sequence diagram

> Prototype recovered from the retired DfE Architecture site (originally `profession/get-help-with-architecture-sequence`, last reviewed 2023-02-15).
> It shows the steps involved in securing architecture support for a project, and was intended to be tested with the actors involved and then refined.
> Comments to the architecture profession mailbox: <architecture.profession@education.gov.uk>

```mermaid
sequenceDiagram
    participant Requestor
    participant DDT Request
    participant Portfolio
    participant Roadmap
    participant Emergency Triage
    participant Profession

    Requestor ->> DDT Request: Define the need and raise
    note over DDT Request: Is this definitely an architecture need?
    DDT Request -->> Profession: Seek advice
    DDT Request -->> Requestor: Help to define the need
    note over DDT Request: Does this fit within an existing portfolio?
    DDT Request ->> Portfolio: Yes: small request
    note over Portfolio: Identify architecture support
    Portfolio ->> Requestor: Confirm support, agree statement of work
    DDT Request ->> Roadmap: Yes: large request, raise canvas
    note over Roadmap: Prioritised?
    Roadmap ->> Portfolio: Yes
    note over Portfolio: Identify architecture support
    Portfolio -->> Emergency Triage: If capacity issues, seek advice
    Portfolio ->> Requestor: Confirm support, agree statement of work
    Roadmap ->> DDT Request: No: confirm line to take (no, but...)
    DDT Request ->> Requestor: Unable to meet demand

    DDT Request ->> Emergency Triage: No: raise for emergency triage
    note over Emergency Triage: Establish portfolio and agree prioritisation
    Emergency Triage ->> Portfolio: Confirm position
    note over Portfolio: Is support available?
    Portfolio -->> Emergency Triage: Seek advice
    Portfolio -->> Profession: Exceptionally, consult profession
    Portfolio ->> Requestor: Yes: Confirm support, agree statement of work
    Portfolio ->> DDT Request: No: Confirm line to take
    DDT Request ->> Requestor: Unable to meet demand
```
