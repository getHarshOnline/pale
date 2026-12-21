+++
description = "Compare new evidence with an accepted claim and the owner\u2019s criteria for a material change."

[guide]

[task]
uses = [{ scope = "local", resource_id = "evidence" }, { scope = "local", resource_id = "sources" }]
outputs = ["In the assessment: baseline, source changes, counterevidence and findings for each claim.", "Inspected coverage, gaps, evidence needed to resume and the owner\u2019s decision."]
+++

# Compare new evidence with an accepted baseline

## Start from the subject as it is now

When a report moves, what else has changed? Start with the subject’s own account, research, sources, relevant code and open work. Separate the accepted position, intended design, configuration and observed results. A paused programme can still be watched. Its owner decides whether implementation resumes.

Follow the owner’s [index, aliases and source identifiers](sources.md#follow-an-index-to-the-saved-source) to the current report. Keep the earlier observation. A hash can identify the saved copy. To know what governs the subject today, read the change.

Suppose the report still says 80% of orders arrived on time. If only its address changed, check the new location and carry on. If the denominator changed from all orders due to orders delivered, which conclusion about late orders survives?

Use the subject, question, schedule, permitted sources, search budget, history window and destination the owner supplies directly or through the workspace. Scheduling, execution and storage remain with the caller.

## Establish the accepted claim

Identify the accepted claim, baseline version, owner, supporting evidence and possible decisions. Before screening new material, say what would strengthen, narrow, contradict or leave the claim intact. If the baseline is missing, keep the new evidence and hold the update.

```mermaid
flowchart TD
    A["Identify the accepted claim and baseline"] --> B{"Can we compare the observations?"}
    B -->|No| C["Keep the finding and withhold the comparison"]
    C --> H{"Does the mismatch undermine an earlier premise?"}
    H -->|Yes| F
    H -->|Unclear or no| I["Name what would allow a comparison"]
    B -->|Yes| D{"Does it change a premise?"}
    D -->|No| E["Keep the claim within the coverage checked"]
    D -->|Yes| F["Follow the premise into affected decisions"]
    F --> G["Propose a revision to the owner"]
```

## Compare source changes and applicability

Compare the passage, population, units, period and method in each revision. Separate a new location or commentary, a correction to the same source and an independent observation. One correction can invalidate a claim. Identify which conclusions relied on the earlier version.

A later observation can also reveal an unsuspected connection between two accurate reports. Explain what led you to compare them, which decision could change and what would show the connection was accidental. Keep the earlier accounts intact.

Compare direct follow-up with the strongest available contradictory or null finding. Examine neglected populations, alternative explanations or a plausible reverse causal direction when they could change the decision. Use another domain's work when the mapping and a test that could disprove it are explicit. Novelty, recency, citation counts and resemblance alone cannot change an accepted claim. Identify gaps and inaccessible counterevidence.

## Change the angle deliberately

If a recurring search turns up the same evidence, which challenge has it neglected? Spend effort where a finding could change the answer. The strongest challenge can be a simpler way of doing the work.

Choose from the gaps in the research so far.

- **The existing approach may be enough.** Compare ordinary configuration, a native feature, a managed service, a mature framework or a simpler workflow.
- **The buyer may have no reason to change.** Look for absent budget, low urgency, poor margins, a long sales cycle, support costs or a preference that defeats the offer.
- **The cause may run the other way.** Test selection bias, accounting timing, survivorship, measurement error or another cause of the observed result.
- **The idea may have failed before.** Study adoption, integration, maintenance, governance, liability and institutional barriers in earlier attempts.
- **Another problem may matter more.** Compare a different buyer, segment, research branch or system boundary.
- **Another field may expose the limit.** Name the source and target objects, what relationship survives the mapping and how to test it. Resemblance alone carries no conclusion.
- **The strongest test may refute the idea.** Seek the observation or experiment most likely to overturn the current explanation.

Keep the owner’s agreed searches, allocation and rotation. A challenge can shape a required search. It cannot excuse skipping one.

For watches that use this method’s defaults, start with roughly 60% of search effort on the current question and dominant explanation, 25% on its strongest rival, simpler substitute or negative result and 15% outside that frame. Adjust the effort to the question and evidence. A weak finding earns no extra weight to fill a quota.

Look at the last seven completed watch results. Favour the least used challenge, then the least recently used. Break any remaining tie in the order above. Avoid using the same challenge more than twice in succession.

With no history, start with the challenge most likely to change the answer. Keep the chosen challenge and material gaps with the existing result. A fruitless search adds no support for a claim. Skip a separate diary of ordinary searches.

Search original research, corrections, replications and useful technical discussion. Check whether the recent evidence is dominated by one author, vendor, dataset or publication. Compare announced capability with shipped use and measured outcomes, internal architecture with independent users, and category demand with residual pain, willingness to pay and voluntary repeat use. Include relevant local and international evidence. Gaps change where effort goes; they never lower the standard for a finding.

Before proposing a new research branch, require a strong primary result or independent credible corroboration, an explicit mapping to this question, a consequence that matters, a possible falsifier and a simpler baseline. One programme may lend another a question or a dimension to examine; it cannot lend an unproved conclusion.

Ask what the search was trying to confirm, which source class dominates, what would make the position wrong and whether more research is avoiding an available experiment or outcome check. If repetition is producing no new observation, make the next useful step a counter-source search or that check rather than another similar brief.

## Connect evidence across the claimed stages

Trace observed input to the decision-relevant outcome. For each transition, define what counts as reaching the next stage and identify entity, event, observation window, unit and denominator. A stage's label tells you only what it is called. Check its definition and the records behind it before you read a new label on the same number as progress through the process.

Join successive stages with stable identifiers or independently checked linkage. Align eligibility, time windows, weights and measurement unit. Account for one-to-many events, repeated observations, expiry and unmatched records before calculating conversion. Distinguish unmeasured, inaccessible, pending and observed zero. Equal totals can describe different populations; a later aggregate cannot fill an earlier cohort gap.

Report conversion using its actual eligible denominator. Keep access, use, completion and attributed outcome distinct when they are the relevant stages. A documented complete case establishes that the path occurred for that case. Population-wide claims and causal credit need their own coverage or attribution evidence.

Test the strongest rival explanation, including reporting lag or changed measurement where plausible. Name the missing join or observation that could distinguish it and what result would change the owner's claim. The owner defines the stages, accepted claim and decision rule.

## Return a proposed finding

For each affected criterion, give the previous claim, the new evidence, how it affects the claim, the proposed conclusion and what would reopen review. Distinguish material change, no material change within inspected coverage and insufficient evidence. Preserve the methods and coverage needed to reproduce the study. Leave a failed route open when it could conceal a decisive observation.

In the requested brief, explain what you learnt, why it matters, the strongest counterexample or uncertainty and what to check next. Separate observations, inferences and proposals. A useful finding can leave the accepted position intact. An unchanged conclusion alone needs no new record. Ask for a decision only where an owner has a choice to make.

Update the research account when the assignment includes it. Check [which decisions and explanations depended on the premise](evidence.md#deliver-the-supported-answer). For a dated watch result, use the configured home and connect a changed interpretation to the living account. Include storage details only when they explain a blocker. The owner decides which proposal to accept and what follows.

A failure to save or deliver a result is separate from a failure to research the question. Preserve completed findings through an authorised available route, state what was saved and what was not, and resume the failed storage or delivery step without repeating research merely to obtain a successful write. Never claim a note is saved before checking it. If the subject changed while delivery was delayed, reassess the affected claims before presenting them as current. Keep unresolved research gaps visible separately from those operational failures.

## Before handing off

- [ ] Are the accepted claim, version, sources and criteria for change identified?
- [ ] Was new evidence read for what it establishes, with origins, corrections and stage measurements distinguished?
- [ ] Are revised conclusions limited to affected claims, with inspected coverage and gaps visible?
- [ ] Does the owner retain the decision to accept the update and its follow-on actions?
