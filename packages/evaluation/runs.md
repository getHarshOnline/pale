+++
description = "Keep replay inputs comparable and trace each result to its run."
see_also = [{ scope = "local", resource_id = "runs/identity" }, { scope = "local", resource_id = "runs/inputs" }, { scope = "local", resource_id = "runs/coverage" }]

[guide]

+++

# Trace evaluation inputs and compare runs

Keep replay inputs comparable and trace each result to its run. Start by fixing the claim, case snapshot, method, prompt and shared dependencies, workflow and adapter, model and settings, validator, output schema, execution mode and available evidence. Distinguish a case, an assessment of it and a provider attempt. Keep raw output, normalized result, evaluator observation and accepted decision separately inspectable. Traces and scores record observations; the system that owns an action establishes whether it occurred.

For a replay of one stage, hold upstream outputs fixed and vary the target stage. For an end-to-end replay, regenerate upstream outputs under the candidate. Pair cases when the question and data permit it. Exclude later labels and outcomes from decision-time inputs, and prevent replay from taking live actions. Count failed attempts, retries, fallback, shadow calls and review in cost and coverage. Resolve disputed labels with independent evidence; leave unresolved cases visible instead of treating them as negative outcomes.

| What needs explaining? | Where to check |
| --- | --- |
| A release passed. Did we run it? | [Compare release evidence with the runtime record](runs/identity.md#verify-release-and-runtime-evidence-separately) |
| Two results have the same label, yet the numbers differ. | [Check the measurement definition](runs/identity.md#check-a-versioned-measurement-definition) and [which method ran](runs/identity.md#check-the-managed-method-that-ran). |
| Did the assigned policy govern the attempt? | [Compare assignment with execution](runs/identity.md#separate-assigned-policy-from-observed-execution) |
| A correction arrived after the decision. | [Reconstruct what the decision-maker could see then](runs/inputs.md#freeze-what-was-available-at-decision-time) |
| Two studies cite the same protocol number. | [Check which comparison each protocol defines](runs/inputs.md#resolve-a-reused-protocol-identifier) |
| Can we include a run from another team? | [Check the external run and what it can establish](runs/inputs.md#admit-an-external-run-without-changing-its-evidence-class) |
| A quiet dashboard suggests fewer failures. | [Trace review coverage, sampling, delivery and cost](runs/coverage.md) |

## Before handing off

- [ ] Keep the inputs, versions and output of each compared run.
- [ ] Rebuild the same comparison before interpreting a change.
- [ ] Separate an input change from a behavioural change.
