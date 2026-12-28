+++
description = "Check each party’s role, what is still owed, who may act and who relies on earlier advice."
uses = [{ scope = "local", resource_id = "review" }]

[guide]

[task]
outputs = ["In the assessment: who introduced, contracted, delivered and was paid, what remains due, what may proceed and who can settle each change.", "When the assignment includes maintaining the account: the authorised updates to the engagement record and each owner's work list."]
+++

# Check what an engagement permits

A customer pays the final invoice and asks for one more demonstration. Is it already owed? Start with the agreement. A handover can still be due after payment. A demonstration for a different audience may need a new decision about what can be shown.

## Keep each party's role clear

Start with the requested next step, its scope and the person responsible for deciding it. Read the engagement's own account and the relevant agreement or instruction. Keep four facts separate: who introduced the work, who contracted, who delivered and who was paid. Name the capacity in which each party acted. An introduction, a reimbursement, repository membership or the folder the files sit in shows only what it records. Take each of the four facts from its own source.

Carry the owner's settled decisions and permissions into the task. An outstanding commitment remains assigned when work pauses, unless the owner releases or changes it. Keep the work's lifecycle, delivery obligations, payment and permission for a particular action distinct. A paid invoice settles that payment; unfinished delivery remains unfinished.

## Continue the agreed work and identify a real change

Compare the requested step with the agreed responsibilities and limits. Continue work already authorised within that scope. Ask the responsible person only about a missing choice or a change that the existing agreement does not cover; explain the exact difference and why it matters. Do the independent preparation that is already permitted while that choice remains open.

Discovery, source access, testing, delivery and publication each have their own scope. An agreement to discuss work may leave access or delivery terms open. State what can be assessed from the available evidence and which observation needs further access. For a read-only review, keep customer contact, edits to client systems, spending, staffing commitments and publication within their separately granted permissions.

## What can the customer still count on?

You told a venue it could release the spare van. The driver’s report covered yesterday’s route. The corrected report comes at three. The venue must choose by noon. Would finishing the investigation at three be good service?

```mermaid
flowchart TD
    A["What did we agree to deliver?"] --> C{"Do the results together support what we said?"}
    B["What reached the customer, by which route?"] --> C
    C -->|Yes| D["Keep the assurance within its scope"]
    C -->|Uncertain or contradicted| E["Who will act on it, and by when?"]
    E --> F["Get the correction to them through the authorised person"]
    F --> G["Check what reached them and what is still queued"]
    G --> H["Settle the outstanding work and update the assurance"]
```

Tell the person who can reach the venue what is in doubt before the option expires. The venue decides about the van. Check that the correction arrived in time. A message in an outbox leaves receipt open. If the venue already knows and has chosen to wait, respect its decision. When the report arrives, restore or revise the assurance and check for an earlier instruction still awaiting execution.

If a dispatcher rescued this delivery, who has to remember next time? The same receipt could follow a one-off exception, a standing change or a bypass of a rule still in force. Check the owner’s decision and what the next run will do before promising a repeat.

## Carry unfinished work through a pause or handoff

Read the latest owner instruction alongside the earlier agreement and the actual project state. Keep the remaining tasks with their responsible owners, including personal work or favours, and preserve why they are paused. A request to resume agreed work carries its existing scope and approvals forward. Reconcile changed access, counterparties or responsibilities where they affect the next action; ask once about any unresolved change.

For an assessment, explain the four roles, settled commitments, work completed and still due, and the evidence for any change. Identify who can settle each missing choice and what can proceed meanwhile. When asked and authorised to maintain the account, update the engagement record and the responsible owners’ work lists within that scope.

## Before handing off

- [ ] Are introduction, contracting, delivery and payment stated separately?
- [ ] Can the next person find the commitments and existing approvals in the assessment or authorised handoff?
- [ ] Does each open question name the actual change or missing choice and who can settle it?
