+++
description = "Check the served release, compression and delivery at each destination. Choose recovery from the changes that actually committed."
uses = [{ scope = "local", resource_id = "release" }]

[guide]
exposure = "internal"
+++

# Read back the release and check the recovery path

## Read back the exact release

For each destination, keep the accepted starting state, intended release and target, dispatch attempt and independent inspection in the existing release record. Check platform build or activation status separately from the bytes or behaviour served to users. A matching target reference does not prove it was served. Inspect intended routes, workloads and users, explicitly reporting missing or unavailable members.

Before dispatch, define how to distinguish intended state, verified starting state, drift and uncertainty. Read the documentation, notices and operating pages for statements that hold only until the release is served. Prepare their replacements as part of the release. During read-back, report any statement the served result contradicts. A timeout or lost response leaves the effect uncertain. Inspect the original target and preserve that attempt before considering another action. Seeing the old state now does not erase earlier success or an unresolved attempt. Retry, compensation and rollback each need permission for the action.

Rehearse a lost response after a real fixture update, a reachable endpoint serving the old release and a partially inspected target set. Confirm inspection detects each case. Report who can resolve each state, what permits wider exposure and which checks remain unrun.

When a release changes a delivery or monitoring route, follow one permitted delivery or scrape to its destination. A configured address tells you where to look. A missing result leaves delivery open.

For a web release, request representative resources with the reader’s usual list of encodings and each supported encoding alone. Compare an omitted `Accept-Encoding` header, an empty one and an explicit request for `identity`. Repeat at each serving layer and vary the request order through each cache. Check the returned encoding, which request headers distinguish cached variants, validators and expiry. Compare decoded bytes with the build. A local preview and a compressed file in the release leave the hosted response untested.

## Check forward rollback

Use forward rollback when the active generation must change while committed history, revocations and other security state continue forward. Identify the current generation, saved artifact proposed for reuse and current scope, permissions, policy, compatibility and dependency versions. A historical digest identifies the artifact; separately check whether it remains usable and permitted today. Revalidate or refuse it when permissions, dependencies, data or compatibility have changed.

Stage it away from the active path. Tie the recovery decision to the expected predecessor and activate under a new identity and fencing token through the owner's release transactions. Preserve the failed generation and its outcome records. Keep revocations and committed history current. State which in-flight work may finish on existing pins and which current permissions require refusal. Check independently owned consumers through their own activation and compatibility observations.

Test permitted reuse, changed predecessor, an artifact with invalidated permission or dependency and interrupted activation. Inspect active identity, served artifact, history, revocations and drained or refused work separately. After an ambiguous reply, reconcile the attempted successor before retrying. Each claimed effect needs an actual observation from its owning system.

## Check a persisted receipt at its commit boundary

Identify the attempt, intended outputs and destination of its completion record. Inspect stored outputs and digests at the point that record claims. If the owner copied or transformed an output, compare resulting bytes with the reviewed input. Checking input alone does not prove saved output. Confirm every named member is readable and matches before exposing a complete record under its final identity.

Test a concurrent reader during record publication, changed output and a collision at the final identity. A new record must become visible complete. A collision must preserve the competing record and its supporting material. If rollback is promised, inspect the restored state and ensure cleanup affects only the failed attempt. For uncertain commit status, retain the evidence and reconcile that attempt before retrying or removing residue.

In the release review, report separately whether the record became visible complete, any claim that it survives a crash, and what independent inspection found. Transaction and storage mechanisms, recovery policy and release permission stay with their owners.

## Worked example

A canary fails. Hold the rollout. Which change reached the destination? Preserve the unexpected difference, identify every affected object and separate the failed attempt’s residue from intervening work. Remove only material you have identified and have permission to remove.

Read the deployed build, settings and migration record. Which steps committed? If the owner admitted the intended successor, reconcile that attempt and complete only the steps still due and permitted. An admission alone leaves the outcome open.

If a migration failed before changing the schema, restoring the verified starting state may suffice. Once the schema changes, keep the rollout on hold and recover forward. An old reader might open the new records even though its writer would drop a field. Rehearse the repair and check served behaviour, committed results and in-flight writes again.
