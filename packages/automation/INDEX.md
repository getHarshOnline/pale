# Automation

Package ID: `pale.automation` · [Manifest](package.toml)

Build and compare workflows, check their effects and retries, and bring in human review when a decision needs it.

Find the title or path without `.md`. Read the shared guides and those for your use. An internal guide supports another entry. A workspace selects exported uses.

## Guides

- [Admit a signal as work only when it asks for a business action](<admit-signals.md>) · `admit-signals` <a id="method-admit-signals"></a>
  Decide whether an incoming signal asks for a business action, and give admitted work an owner, a deadline and an escalation.
  - Read first: [Trace workflow identity, effects and replay](<workflow.md>).
  - Read as needed: [Check operator review and permission to act](<human-review.md>).
- [Check a workflow change before it goes live](<check.md>) · `check` <a id="method-check"></a>
  Before a workflow goes live, check failures, manual intervention and what a rehearsal leaves for the next run.
  - Uses · guide, task
  - Read first: [Trace workflow identity, effects and replay](<workflow.md>), [Check operator review and permission to act](<human-review.md>).
  - Read as needed: [Admit a signal as work only when it asks for a business action](<admit-signals.md>), [Check the applied rule, schedule and caller contract](<rules.md>).
- [Check an Appsmith application and its operator journey](<appsmith.md>) · `appsmith` <a id="method-appsmith"></a>
  Check an Appsmith application, its saved revision and the operator journey.
  - Uses · guide, stack
  - Read as needed: [Check operator review and permission to act](<human-review.md>).
- [Check an n8n workflow before deployment and after failure](<n8n.md>) · `n8n` <a id="method-n8n"></a>
  Compare generated, imported and active n8n workflows, preserve the operator’s canvas, diagnose slow loops and check routing and recovery.
  - Uses · guide, stack
  - Read as needed: [Trace workflow identity, effects and replay](<workflow.md>).
- [Check callbacks and destination identity](<callbacks.md>) · `callbacks` <a id="method-callbacks"></a>
  Check callbacks, destination identity and refreshed authentication.
  - Read first: [Trace workflow identity, effects and replay](<workflow.md>).
- [Check operator review and permission to act](<human-review.md>) · `human-review` <a id="method-human-review"></a>
  Check human-in-the-loop (HITL) decisions, usable reviews and the result actually applied.
- [Check the applied rule, schedule and caller contract](<rules.md>) · `rules` <a id="method-rules"></a>
  Check applied rules, scheduled runs and the evidence needed to move from shadow decisions to automation.
  - Read first: [Trace workflow identity, effects and replay](<workflow.md>).
  - Read as needed: [Identify which release, method and run support the claim](<../evaluation/runs/identity.md>).
- [Commit results once and retry from durable state](<retry.md>) · `retry` <a id="method-retry"></a>
  Use it to apply the command-retry method to queue expiry, final results, queued prerequisites, reporting and a shared allowance for provider calls.
  - Read first: [Trace workflow identity, effects and replay](<workflow.md>), [Check commands that may be retried](<../architecture/retry.md>).
  - Read as needed: [Keep model-assisted work within its value and budget](<../model-work/cost.md>).
- [Deliver committed occurrences and recover history](<delivery.md>) · `delivery` <a id="method-delivery"></a>
  Use it when delivery depends on a source commit, to record the occurrence in that transaction and keep the source record, attempt, acknowledgement and effect distinct.
  - Read first: [Trace workflow identity, effects and replay](<workflow.md>).
- [Trace workflow identity, effects and replay](<workflow.md>) · `workflow` <a id="method-workflow"></a>
  Trace a request to its result through ordinary routes, retries and replay. Find who makes each decision.
  - Read as needed: [Check callbacks and destination identity](<callbacks.md>), [Deliver committed occurrences and recover history](<delivery.md>), [Commit results once and retry from durable state](<retry.md>), [Check the applied rule, schedule and caller contract](<rules.md>).

## Tasks

- [Check a workflow change before it goes live](#method-check)
- [Check delegated work across independently owned systems](<delegation.md>) · `delegation` <a id="method-delegation"></a>
  Check dispatch prerequisites and each owner’s result in a delegated workflow.
  - Read first: [Trace workflow identity, effects and replay](<workflow.md>).
- [Compare saved workflow and application exports](<exports.md>) · `exports` <a id="method-exports"></a>
  Compare saved n8n workflows, Appsmith unpublished exports or saved-import receipts with the configured verifier.
  - Read first: [Establish what actually ran](<../engineering/execution.md>).

## Stacks and tools

- [Check an Appsmith application and its operator journey](#method-appsmith)
- [Check an n8n workflow before deployment and after failure](#method-n8n)
- [verify-exports](<verify-exports.toml>) · `verify-exports` <a id="method-verify-exports"></a>
  Compare the selected saved workflow or application artifacts and report coverage and differences.
  - Uses · tool recipe

## Policies and other resources

- [export-policy](<export-policy.toml>) · `export-policy` <a id="method-export-policy"></a>
  - Uses · capability policy
