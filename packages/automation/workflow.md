+++
description = "Trace a request to its result through ordinary routes, retries and replay. Find who makes each decision."
see_also = [{ scope = "local", resource_id = "delivery" }, { scope = "local", resource_id = "retry" }, { scope = "local", resource_id = "callbacks" }, { scope = "local", resource_id = "rules" }]

[guide]
+++

# Trace workflow identity, effects and replay

Draw the workflow from the request to the observed result. At each step name the owner, input, output, allowed effect and safe failure. Keep the business object, request, execution, provider attempt and effect IDs separate. Give the effect one idempotency key across retries, with its expected revision and a rejection rule for a different payload.

Save the intent before the effect can happen. Set a retry limit, say where exhausted jobs go and name who resolves them. Identify the system that records completion. A dispatch record says only that the request left the queue.

If a reply goes missing, check what the destination committed under the original key. Keep a committed result. A confirmed absence can permit a retry. If the outcome is unknown, reconcile the attempt or verify that the destination prevents duplicates for the same key and payload. Otherwise isolate it. Retry only work still due, permitted and safe within the limit.

```mermaid
flowchart TD
    A["Incoming request"] --> B{"Permitted now?"}
    B -->|No| C["Hold or refuse the affected action"]
    B -->|Yes| D["Record intent and send under the same effect ID"]
    D --> E{"What does the destination show?"}
    E -->|Committed| F["Keep the result. Check whether a report is due and permitted"]
    E -->|Confirmed absent| G{"Still due and safe to retry within the limit?"}
    G -->|Yes| B
    G -->|No| C
    E -->|Unknown| H{"Verified duplicate protection for this retry?"}
    H -->|Yes| G
    H -->|No| I["Isolate and reconcile the original attempt"]
    I -->|New evidence| E
```

A library lends a book and the statistics export fails. If the export is still due and permitted, retry only that report from the recorded loan, keeping its original reporting identity. If evidence of the borrower’s entitlement was missing before lending, the loan itself must wait.

Choose live, shadow or replay at entry and pass that mode to every child. List writes, labels, callbacks, notifications and provider routes. Replay uses a fixed input set, separate identities and providers that refuse live effects. Test a missing or conflicting mode in a child. Give the work queue, human review and telemetry separate state and recovery paths. A telemetry outage must not cause a business action to repeat.

Name the result that ends the workflow, including any downstream queue or service it must observe. An accepted job is still pending until the owning service reports the required outcome. Give that observation one owner, resolve lost replies under the same retry rules and check the actual candidate again when a delayed action resumes. For example, “prepare a change for review” ends before merge, even when all checks pass; “integrate the approved change” also requires the target branch to contain the resulting revision. Pass this stopping point to children separately from live, shadow or replay mode.

## Who chose the route?

A depot replaces four screens with one. In the trial every parcel arrived. What did the trial give the clerk?

```mermaid
flowchart LR
    A["Read address"] --> B["Look up district"]
    B --> C["Check collection time"]
    C --> D{"One eligible route?"}
    D -->|Yes| E["Print label"]
    D -->|No| F["Ask dispatch to resolve it"]
```

```mermaid
flowchart LR
    A["Receive parcel"] --> B{"Where does the route code come from?"}
    B -->|Checked upstream| C["Scan and print"]
    B -->|Clerk works it out| D["Consult tables and enter code"]
    D --> C
    B -->|Missing or disputed| E["Who can recover the job?"]
```

Start both attempts with what the clerk actually receives. A walkthrough that supplies the code has done part of the job. Compare decisions, lookups, mistakes and recovery on an ordinary parcel and one that misses the last collection. If intake already supplies a checked code, verify the shorter route on its own merits.

Follow a reroute through each consumer. Does the replacement label reach the driver? What happens to the old collection, the charge and the exception report if a clerk makes the change by hand?

## Choose the check

| If you are doing this | Read this |
| --- | --- |
| <a id="deliver-from-a-committed-occurrence"></a>Check an occurrence, producer ordering, delivery or reconnect. | [Deliver committed occurrences and recover history](delivery.md#deliver-from-a-committed-occurrence) |
| <a id="qualify-a-separately-authorized-delivery"></a>Check a delivery that needs separate permission. | [Check a separately permitted delivery](delivery.md#qualify-a-separately-authorized-delivery) |
| Check queue expiry, terminal results, prerequisites or reporting. | [Commit results once and retry from durable state](retry.md) |
| Check a callback, acknowledgement or refreshed authentication. | [Check callbacks and destination identity](callbacks.md) |
| <a id="keep-the-caller-contract-stable-across-implementations"></a>Check a policy change, schedule or replacement implementation. | [Check the applied rule, schedule and caller contract](rules.md#keep-the-caller-contract-stable-across-implementations) |

## Before handing off

- [ ] Keep business, attempt and effect identities distinct.
- [ ] Check read-back, retry and cancellation under the original effect identity.
- [ ] Run replay with separate inputs and no live effects.
- [ ] Name the owner and next safe action for unknown outcomes.
