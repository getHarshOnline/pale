+++
description = "Plan work that crosses owners, reviews or sessions. Establish what each person needs from the others and how they can continue."

[guide]

[task]
uses = [{ scope = "external", resource = { package_id = "pale.engineering", resource_id = "handoff" } }]
outputs = ["In the task’s plan or reply: ordered work, inputs, owners, checks, handoffs and conditions for stopping or resuming."]
+++

# Plan work across owners, reviews or sessions

Use this method when authorised work crosses sessions, owners or required reviews and cannot depend on someone remembering the conversation. Divide it into results that can be checked separately, then order them by what each needs from the others.

## Start with the request and current sources

Read the intended outcome and exclusions, the current files and repository revision, limits on ownership and changes, time and cost budgets, acceptable risk, and the checks that will establish completion. Carry permissions already given with the plan. Keep disputed assumptions visible and say what a resumed session must check again.

“How might we simplify this?” can still be a question. Identify what could settle it before assigning implementation. Separate work ready to start from work with a known dependency and work whose purpose you would have to guess.

## Give each part a result and a restart point

Give each result its inputs, owner, permitted changes, expected artifact, acceptance check and point of return. Order the work by what each part needs. Work can proceed in parallel with separate write scopes and no outstanding dependency between the parts.

An editor asks for a figure that readers can reproduce. The analyst sends the editor an accurate chart. Can a reader change the date range and draw it again? If the source is private, settle what a reader may use before promising a reproducible example. Check the chart with the editor and try the example with what a reader will actually receive.

When review is required, give the next worker the named, accepted version. If new evidence changes the plan, update the steps that depend on it. Keep the earlier choice and the reason for revisiting it.

## Resume from a decision

Suppose a client approved the figures in a report and asked you to hold distribution. A new analyst corrects a column label. Does the correction change which figures readers would compare? Follow that question back to the evidence and the scope of the review. Reopen only the affected decisions. The hold on distribution still applies.

```mermaid
flowchart TD
    A["What was accepted?"] --> B{"Does the new evidence matter to this step?"}
    B -->|Yes| C["Recheck the premise and affected decisions"]
    C --> D{"Does the step still have the evidence and authority it needs?"}
    B -->|No| D
    D -->|Yes| E["Continue from the accepted work"]
    D -->|No| F["Return the open question to its owner"]
    F --> G["Continue independent work"]
```

## Return a usable plan

Put the ordered work, handoffs, risks and open questions in the task's existing plan or reply. Use a dependency graph when it helps. Finish dividing when each part has one coherent result, one owner and a check a fresh worker can run without hidden context. The plan coordinates work; starting it or accepting its result still uses the owner's actual permissions and decisions.

## Before handing off

- [ ] Is each part ordered after the inputs it needs?
- [ ] Does each part have a restart point and a meaningful check?
- [ ] Can the next worker see the choices still unresolved?
