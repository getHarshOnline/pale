# Model Work

Package ID: `pale.model-work` · [Manifest](package.toml)

Choose and adopt models, compare representations and artifacts, estimate cost and runtime, and review their lifecycle.

Find the title or path without `.md`. Read the shared guides and those for your use. An internal guide supports another entry. A workspace selects exported uses.

## Guides

- [Build, release and maintain a model reproducibly](<build.md>) · `build` <a id="method-build"></a>
  Build, evaluate, release and monitor a reproducible model with clear requirements for promotion and rollback.
  - Uses · guide, task
  - For the task, first read [Trace evaluation inputs and compare runs](<../evaluation/runs.md>), [Compare changes separately and together](<../evaluation/compare.md>).
  - The task can call on the role from [Review a machine-learning change](<review.md>).
- [Check a model or dataset at its intended revision](<artifact.md>) · `artifact` <a id="method-artifact"></a>
  Check the revision, files, access and use permissions behind a proposed model or dataset.
  - Uses · guide, task
- [Compare a model's full runtime on its intended hardware](<compare-runtime.md>) · `compare-runtime` <a id="method-compare-runtime"></a>
  Compare quality, latency, memory and failure behaviour for the full model runtime on its intended hardware.
  - Uses · guide, task
  - For the task, first read [Trace evaluation inputs and compare runs](<../evaluation/runs.md>).
- [Compare learned representations and sparse dictionaries](<representations.md>) · `representations` <a id="method-representations"></a>
  Compare paired activations, sparse reconstruction and feature stability for claims about internal representations.
  - Uses · guide, task
  - Read first: [Check numerical results against independent references](<../evaluation/numbers.md>), [Compare changes separately and together](<../evaluation/compare.md>).
- [Compare models with the same resource budget](<compare-resources.md>) · `compare-resources` <a id="method-compare-resources"></a>
  Compare model routes using the same resource budget, required capabilities and controls.
  - Uses · guide, task
  - For the task, first read [Keep model-assisted work within its value and budget](<cost.md>), [Trace evaluation inputs and compare runs](<../evaluation/runs.md>).
  - Read as needed: [Check whether an evaluation method can support the decision](<../evaluation/instrument.md>).
- [Decide whether a product needs machine learning](<adopt.md>) · `adopt` <a id="method-adopt"></a>
  Decide whether machine learning improves a product enough to justify its data needs, operating cost and risk.
  - Uses · guide, task
  - Read as needed: [Choose the decision type and when to defer](<../evaluation/decision.md>).
- [Inspect the Hugging Face Hub](<hugging-face.md>) · `hugging-face` <a id="method-hugging-face"></a>
  Inspect the required Hugging Face metadata at the intended repository revision.
  - Uses · guide, stack
  - Read as needed: [Check the evidence for a proposed source use](<../research/source-rights.md>).
- [Keep model-assisted work within its value and budget](<cost.md>) · `cost` <a id="method-cost"></a>
  Choose a model route that meets the task’s quality and budget, including context, retries, caches and repeated calls.
  - Uses · guide, task
  - Read as needed: [Compare changes separately and together](<../evaluation/compare.md>), [Check what an analysis counts](<../evaluation/rows.md>).

## Tasks

- [Build, release and maintain a model reproducibly](#method-build)
- [Check a model or dataset at its intended revision](#method-artifact)
- [Compare a model's full runtime on its intended hardware](#method-compare-runtime)
- [Compare learned representations and sparse dictionaries](#method-representations)
- [Compare models with the same resource budget](#method-compare-resources)
- [Decide whether a product needs machine learning](#method-adopt)
- [Keep model-assisted work within its value and budget](#method-cost)

## Roles

- [Review a machine-learning change](<review.md>) · `review` <a id="method-review"></a>
  Independently review a model change and the evidence supporting its acceptance.

## Stacks and tools

- [Inspect the Hugging Face Hub](#method-hugging-face)
