+++
description = "Give an independent reviewer the current brief, originals and exact artifact; obtain findings that state what the reviewer actually inspected."
uses = [{ scope = "local", resource_id = "design" }]

[guide]
+++

# Review the current design independently

Use this method when an independent review is requested or required. Work in the brief, change or review that already exists, in its format. Pass the resolved harness root and its applicable procedure to the reviewer. Use the supplied root directly. If it still needs resolution, read the root field and open other binding fields only when the review needs them. Keep a read-only review within the permitted sources. Supply the original request, corrections, selected references and their roles, approvals, and open findings separately from the exact plan, build or encode. Identify the revision, scope, permitted checks and requested return. Keep owner requirements distinct from the author's choices.

## Match the verdict to the decision

A focused review covers the changed surface and the direct dependents whose behavior it can alter. Carry forward earlier findings only where the affected references, joins and criteria still support them at the current revision. Keep criteria outside the review visibly open. Clearance for the whole deliverable requires evidence for the whole decision.

## Make the originals available to the reviewer

Include the selected source locations and revisions in the review inputs. Check that the reviewer can actually open those originals through a permitted route. Naming a reviewer role or finding a tool gives no access by itself. Keep access within the selected sources. In the existing review, say which originals the reviewer opened and which were missing, changed or refused. If the named role cannot open them, use a permitted independent fallback with the same packet and scope.

If no independent route can open the originals, a reviewer may assess the supplied material within its authorised scope. Label that verdict with what it was based on, including anything the parent session read back, and say that the sources have not yet been independently checked.

### Review from captured text

When the selected review contract uses sealed captured text, have its native owner admit the exact packet bytes and bind their digest to the review. This branch qualifies that captured-source boundary; it does not require a helper or new snapshot for every ordinary source review. The packet holds each captured source text under a named slot. Give the reviewer the slot names and the packet's expected digest (its SHA-256 hash), and a reader that refuses any slot outside the selection and any old digest. Before relying on the reader, ask it for an excluded source and for an old packet and see both refused. Pale's review packet helper validates the packet and source digests and returns only the selected captured bytes. The owner still supplies the native binding, source-use authority and current revision evidence. Record a captured read at its captured revision. A claim about the source as it is now needs a native read-back of the live source.

On resume, compare every current input with the packet the reviewer actually saw. A changed request, correction, reference, approval, finding or artifact reopens the affected findings. Where those findings require independent review, supply the current inputs through the selected independent route. Use a fresh reviewer where the contract or independence risk requires it; do not reopen an unaffected verdict merely because an unrelated source changed. Retain the earlier verdict with its scope and link it from the successor. Restoring the parent session carries context for the earlier review.

Discover delegation through the current host. Use a named role when the host lists and confirms its selection. A task label records the task's identity. If the role is unavailable or dispatch fails, use the same packet and role procedure with a fresh generic delegate or independent human. Follow the caller's authority for delegation. Keep the actual method, reviewer and scope with the verdict in the existing review. A dispatch record shows the review started. Count the review as done when that reviewer has read the originals and returned a verdict for this request at the requested scope. Distinguish self-review when independence is unavailable. The owner decides approval and carries out any implementation, acceptance or release.

## Before handing off

- [ ] Did the reviewer receive the originals and current artifact for the stated decision?
- [ ] Could the reviewer inspect the relevant inputs independently?
- [ ] Are the reviewer’s findings and the owner’s decision attributed separately?
