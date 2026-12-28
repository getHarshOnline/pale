+++
description = "Write a self-contained instruction with the outcome, sources, permissions and a clear finish; return the improved draft."
see_also = [{ scope = "local", resource_id = "diagnose" }]

[guide]

[task]
outputs = ["In the reply: revised instruction, reasons for material changes, open assumptions and component choices checked."]
+++

# Write an instruction an agent can follow

Use this method to improve a draft request. Return the revised instruction and a short explanation of what you clarified; carrying out the request is a separate task.

## Find the task behind the draft

Read the original request and its corrections. Establish the outcome, who will do the work, the sources they need, constraints, permissions already given and the form of the result. Check that a named tool or component exists and can do the job before making the instruction depend on it.

Separate the desired result from the draft's chosen wording. Keep deliberate ambiguity and voice while repairing omissions that would change the result. Resolve missing sources, unclear ownership, hidden assumptions and conflicting constraints. Say what a satisfactory result will show. A formatting requirement helps present that result; it cannot substitute for it. Leave a capable executor room to reason instead of prescribing unnecessary intermediate steps.

## Carry the whole request, with its limits

Say what to do in the words someone would use to ask for it. Lead with one clear objective and include the context that changes the work. Carry the user's original request, material corrections, settled decisions and existing approvals together. Distinguish them from earlier proposals, observed results and unanswered claims. Name the instructions still in force and those superseded. Link the evidence that supports a result; an earlier assistant's summary helps locate it but does not replace it.

Simplify the wording without losing features, cases or examples that change what the worker would do. Say which question a check answers, when to stop and where its result belongs. Often the changed page, code, a maintained test or a sentence in the reply will do. Keep the records the product needs. Ask for a separate report only when the task or a later reader needs one. Include raw output when it explains a failure.

Name a reusable method, role or tool by the job it does. Link it where the worker needs to decide. “See retries” leaves the hard part to the reader. Try “The request timed out. Before sending it again, [check whether the first request took effect](diagnose.md#match-recovery-to-what-is-known).” Keep the local target and permission with the task.

Say what may change and what must stay intact. Continue through authorised work. Ask only for a material choice or permission still missing, keeping independent work moving. Keep the opening rules short. Strengthen an existing rule where it applies and put its fuller explanation below.

Would a reader still recognise a dangerous action if the link never opened? Keep the immediate precaution beside the action.

Check the route from the worker’s starting point. A catalogue can name a method whose selected release omits it. Say separately what the host declared, what reached the session and what you observed the worker do.

## Finish with a usable handoff

Use representative checks to show how the instruction is found, where it leads and whether it causes unwanted work. Return the revised instruction, material reasons, open assumptions and component choices checked in the requested destination. Finish when a fresh executor can identify the outcome, sources, permissions, constraints and expected result without reconstructing the conversation. End the resulting instruction path once with three or four questions about its result, rather than repeating the steps on every supporting page. Improving an instruction gives no extra permission to perform the work it describes.

## Before handing off

- [ ] Does the draft keep the original task and constraints?
- [ ] Do representative checks cover how the instruction is found and unwanted work it might trigger?
- [ ] Does the reply give the draft and what the representative checks showed?
