# Evaluation

Package ID: `pale.evaluation` · [Manifest](package.toml)

Check decisions, compare and replay runs, calibrate tests, trace results and evaluate candidates independently.

Find the title or path without `.md`. Read the shared guides and those for your use. An internal guide supports another entry. A workspace selects exported uses.

## Guides

- [Check a workbook export or reconstructed view](<workbook.md>) · `workbook` <a id="method-workbook"></a>
  Check workbook bytes, required model features and recalculated output separately.
  - Uses · guide, task
  - Read first: [Trace evaluation inputs and compare runs](<runs.md>).
- [Check how a provider returns decisions](<typesafe.md>) · `typesafe` <a id="method-typesafe"></a>
  Check how the selected provider returns decisions and confidence.
  - Uses · guide, stack
  - Read as needed: [Choose the decision type and when to defer](<decision.md>).
- [Check notebook execution and exported results](<jupyter.md>) · `jupyter` <a id="method-jupyter"></a>
  Use it to execute a notebook in a clean process in the approved environment and to check that the export carries the computed results.
  - Uses · guide, stack
  - Read as needed: [Make decision notebooks reproducible](<notebook.md>).
- [Check numerical results against independent references](<numbers.md>) · `numbers` <a id="method-numbers"></a>
  Check numerical results against independent references, boundary cases and justified tolerances.
- [Check reference answers and fix dataset membership](<reference.md>) · `reference` <a id="method-reference"></a>
  Check reference answers, acceptance, eligibility for each split and fixed dataset membership.
  - Uses · guide, task
  - For the task, first read [Trace evaluation inputs and compare runs](<runs.md>).
- [Check the candidate an optimiser produces](<optimisation.md>) · `optimisation` <a id="method-optimisation"></a>
  Check the solver's emitted candidate, its feasibility and what the search actually proves.
  - Uses · guide, task
  - Read first: [Check numerical results against independent references](<numbers.md>).
- [Check trace identities, datasets and scores](<langfuse.md>) · `langfuse` <a id="method-langfuse"></a>
  Check trace identities, dataset membership and score targets.
  - Uses · guide, stack
  - For the stack, first read [Use Langfuse's skill and native tools](<langfuse-tools.md>).
  - For the guide, consult [Use Langfuse's skill and native tools](<langfuse-tools.md>), [Trace evaluation inputs and compare runs](<runs.md>) as needed.
  - For the stack, consult [Trace evaluation inputs and compare runs](<runs.md>) as needed.
- [Check what an analysis counts](<rows.md>) · `rows` <a id="method-rows"></a>
  Check what an analysis counts, how rows join and how totals and denominators reconcile.
- [Check whether an evaluation method can support the decision](<instrument.md>) · `instrument` <a id="method-instrument"></a>
  Test evaluation controls, thresholds and rubric examples, and state what comparisons they support.
  - Uses · guide, task
  - Read first: [Trace evaluation inputs and compare runs](<runs.md>).
  - For the task, first read [Check numerical results against independent references](<numbers.md>).
  - Read as needed: [Compare changes separately and together](<compare.md>).
- [Choose the decision type and when to defer](<decision.md>) · `decision` <a id="method-decision"></a>
  Choose the decision type, check calibration and define when to defer.
  - Read as needed: [Freeze the decision-time inputs for a fair replay](<runs/inputs.md>).
- [Compare changes separately and together](<compare.md>) · `compare` <a id="method-compare"></a>
  Compare changes separately and together under matched conditions, with independent acceptance evidence.
  - Read as needed: [Check whether an evaluation method can support the decision](<instrument.md>).
- [Keep a candidate's review history](<review.md>) · `review` <a id="method-review"></a>
  Fix the candidate and brief, separate production from review, and preserve findings, responses and stopping reasons.
- [Make decision notebooks reproducible](<notebook.md>) · `notebook` <a id="method-notebook"></a>
  Run a notebook from clean state and check for leaked information.
  - Read as needed: [Check notebook execution and exported results](<jupyter.md>), [Trace evaluation inputs and compare runs](<runs.md>).
- [Trace evaluation inputs and compare runs](<runs.md>) · `runs` <a id="method-runs"></a>
  Keep replay inputs comparable and trace each result to its run.
  - Read as needed: [Check trace coverage, sampling and review costs](<runs/coverage.md>), [Identify which release, method and run support the claim](<runs/identity.md>), [Freeze the decision-time inputs for a fair replay](<runs/inputs.md>).
- [Use Langfuse's skill and native tools](<langfuse-tools.md>) · `langfuse-tools` <a id="method-langfuse-tools"></a>
  Use Langfuse's official skill and available CLI or MCP for the selected task, checking versions, permissions and the relevant workflow.
  - Read as needed: [Check trace identities, datasets and scores](<langfuse.md>).

## Tasks

- [Check a workbook export or reconstructed view](#method-workbook)
- [Check reference answers and fix dataset membership](#method-reference)
- [Check the candidate an optimiser produces](#method-optimisation)
- [Check what the evidence says about a relation](<relations.md>) · `relations` <a id="method-relations"></a>
  Distinguish direct relation evidence, derived reachability and other properties that need separate proof.
  - Read first: [Trace evaluation inputs and compare runs](<runs.md>).
- [Check whether an evaluation method can support the decision](#method-instrument)
- [Reconcile two independent reviews](<review/two.md>) · `review/two` <a id="method-review/two"></a>
  Reconcile two independent reviews while keeping disagreement visible.
  - Read first: [Keep a candidate's review history](<review.md>).
  - The task can call on the role from [Evaluate a candidate without changing it](<review/independent.md>).
- [Review a replay or notebook comparison](<compare-runs.md>) · `compare-runs` <a id="method-compare-runs"></a>
  Review a replay or notebook comparison against the exact claim it makes.
  - Read first: [Choose the decision type and when to defer](<decision.md>), [Trace evaluation inputs and compare runs](<runs.md>), [Make decision notebooks reproducible](<notebook.md>), [Compare changes separately and together](<compare.md>), [Check numerical results against independent references](<numbers.md>).
  - Read as needed: [Check whether an evaluation method can support the decision](<instrument.md>).
- [Review successive versions of a candidate](<review/revise.md>) · `review/revise` <a id="method-review/revise"></a>
  Review successive candidate versions against the same rubric and examples.
  - Read first: [Keep a candidate's review history](<review.md>).
  - The task can call on the role from [Produce a candidate for review](<review/generate.md>).
  - The task can call on the role from [Evaluate a candidate without changing it](<review/independent.md>).

## Roles

- [Evaluate a candidate without changing it](<review/independent.md>) · `review/independent` <a id="method-review/independent"></a>
  Review a fixed candidate independently against the agreed rubric, examples and evidence.
  - Read first: [Keep a candidate's review history](<review.md>).
- [Produce a candidate for review](<review/generate.md>) · `review/generate` <a id="method-review/generate"></a>
  Propose the next candidate within scope and answer review findings without treating its rationale as evidence.
  - Read first: [Keep a candidate's review history](<review.md>).

## Stacks and tools

- [Check how a provider returns decisions](#method-typesafe)
- [Check notebook execution and exported results](#method-jupyter)
- [Check trace identities, datasets and scores](#method-langfuse)

## Other supporting resources

- [Check trace coverage, sampling and review costs](<runs/coverage.md>) · `runs/coverage` <a id="method-runs/coverage"></a>
  Use it to keep every assigned case in the fixed comparison and to separate coverage, sampling and spending.
  - Uses · guide (internal)
  - Read first: [Trace evaluation inputs and compare runs](<runs.md>).
- [Freeze the decision-time inputs for a fair replay](<runs/inputs.md>) · `runs/inputs` <a id="method-runs/inputs"></a>
  Fix the inputs available at decision time for a fair replay.
  - Uses · guide (internal)
  - Read first: [Trace evaluation inputs and compare runs](<runs.md>).
- [Identify which release, method and run support the claim](<runs/identity.md>) · `runs/identity` <a id="method-runs/identity"></a>
  Use it to match each claim to the release, runtime and permission evidence that can establish it.
  - Uses · guide (internal)
  - Read first: [Trace evaluation inputs and compare runs](<runs.md>).
