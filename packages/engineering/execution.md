+++
description = "Connect a claim to the actual command, inputs and structured result, including child tasks, restoration and cleanup."
+++

# Establish what actually ran

Before you report that something ran, connect the selected tool and its contract to the invocation that actually ran. For a repository command, identify the checkout and revision or local changes, launcher, working directory, arguments and required environment. Check what the command may change and the permission for those effects.

A generated instruction can name a tool whose launcher is missing on this machine. Check the actual launcher, runtime, dependencies and writable scratch location under the chosen execution rules. Say where a failed attempt stopped.

When an agent calls a tool, match the displayed name to the call in the host’s event record. Compare the call ID, session, working directory and exact command or structured input. Changed arguments, extra shell actions or a substitute tool describe another call. For this same call, read Pale’s operation records. Did Pale admit it? Which obligations did the evidence settle? A process can exit successfully with an obligation still open.

Read the host’s structured result, the service’s own record or the observed process status. Check the returned outcome, counts and reasons against the inputs and outputs the request covered. Say which part succeeded even if the whole operation reported success. Output text alone leaves success or failure unknown. A setup failure leaves the unexecuted checks pending.

Suppose an import request returns a success status for a batch of ten orders. The result lists nine accepted and one rejected. Check the stored orders and the reason for rejection. Repeating all ten could duplicate nine orders. Retry only work still due, authorised and safe to repeat. Reconcile an unknown result with the original request first.

## Check shared-state work and recovery

Before concurrent work, identify what each task reads, writes and owns as scratch space. Independent tasks can overlap within the permitted capacity. Mutating one shared checkout, checking it and restoring it requires exclusive access for that whole sequence. Establish that access explicitly; a temporary workspace or job limit alone does not provide it.

Account for every started child before combining results. On cancellation, stop and join the work owned by this attempt using the system's recovery procedure. Retain each child's input identity, status and diagnostics in the run results. A successful sibling cannot hide a failure or missing result, and a quiet log does not establish that a process has stopped.

Read back restoration and cleanup separately from the assertions. Failed cleanup leaves validation incomplete. Clean only this attempt's resources and keep unrelated state intact. When checking an orchestrator's shared-state or recovery behaviour, make a child fail, interrupt the work and make restoration fail at the point you are checking. Reuse those results until the relevant rules change. The system running the work supplies the commands, scheduling, capacity and recovery mechanics.

If Pale's route is unavailable, leave that route unexecuted. When the owner permits running the tool directly, use the same candidate and conditions, then identify that route, result and artifacts in the run's own record or reply.

## Before handing off

- [ ] Does the reported result identify the actual command, inputs, source state and permitted effects?
- [ ] Did the required assertions run, with every child’s outcome and any missing result accounted for?
- [ ] Were restoration and cleanup checked separately, and are incomplete stages still visible?
