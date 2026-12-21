+++
description = "Frame a money question so one run can answer it: whose books, which facts and rules, what is unknown and what counts as failing."

[task]
uses = [{ scope = "external", resource = { package_id = "pale.assurance", resource_id = "rules" } }, { scope = "external", resource = { package_id = "pale.research", resource_id = "evidence" } }]
outputs = ["A question the workspace can run: the book owner, the permitted sources and grants, the selected Packs, the observation date, the scenarios and the unknowns declared as swept.", "The facts that are missing, stale or in conflict, each with the owner who can settle it."]
+++

# Frame a money question

Can the owner meet the obligations and goals at the proposed monthly amount? Which choices stay open, and what, if anything, fails first? Name the person or organisation whose books the question uses. For an organisation, identify the seat authorised to ask it. A question over several owners reads each set of books under its own grant and records nothing of its own.

Which facts can the run use? Give each fact its source and permission to read it. Identify the Pack of rule values for the period by identity and hash. Set the observation date, scenarios and failure conditions before calculating. Declare which unknowns the run may vary across a range. Stop on any other missing, stale or conflicting input and name who can resolve it. If timing matters, check that the run can distinguish the events in question.

The owner may have a particular meaning for a reserve or a recovered loss. Keep those judgements with the question so the reader can interpret the result. The engine does not calculate with them.

```mermaid
flowchart TD
    Q["Whose obligation might fail, and when?"] --> S["Dated facts and permission for each source"]
    Q --> R["Rules for this period and proposed scenarios"]
    S --> C{"Can the run answer this question?"}
    R --> C
    C -->|No| H["Return the gap to the responsible owner"]
    C -->|Yes| A["Compare scenarios and report any failure the run can locate"]
    A --> D["The owner weighs the trade-offs and decides"]
```

A scenario is a declared intervention: a dated change to the books, never an observed fact. The scenarios a question compares are its arms. Income enters two ways: swept like the amount set aside, or as dated income scenarios, each marked known, unknown or hypothetical with its source.

Research which rules apply before selecting a Pack, and judge what the sources support. Obligations come first; the flexible decisions sit inside the room they leave. Sweep the amount set aside rather than asserting one figure, and let a conflict between goals show instead of inventing income to cover it.

## Before handing off

- [ ] Does the question name its owner, every fact it needs with its source and grant, the Pack and the observation date?
- [ ] Are the unknowns declared as swept, with everything else known or reported as missing, stale or conflicting?
- [ ] Does it say, before any run, what it treats as failing and which choices it leaves open?
