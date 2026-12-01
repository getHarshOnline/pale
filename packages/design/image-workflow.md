+++
description = "Check an image workflow from the brief and permitted source uses through its actual run, reviewed output and destination-specific export."
uses = [{ scope = "local", resource_id = "design" }]
see_also = [{ scope = "local", resource_id = "assets" }, { scope = "local", resource_id = "generate" }]

[guide]

[task]
uses = [{ scope = "local", resource_id = "independent" }, { scope = "local", resource_id = "creative-work" }]
outputs = ["Exact candidate, source and run checks, observations and unrun checks in the existing production record or reply.", "Owner decisions still needed for execution, export or publication."]
+++

# Check an image workflow from request to export

Use this method to check whether the application can produce the requested image and deliver the right export. For creating or correcting the asset itself, use [Make an asset that belongs in its destination](assets.md). For a generator choice or defect, follow [Choose and diagnose a generation method](generate.md).

## Identify the brief and what each source supplies

Choose one intended use and destination. Read the accepted brief, creative direction and corrections with the source owner. State what the image must preserve, what may change, and which claims it depicts. Identify each source by its owner, its revision or a hash of its file, and the role it was given. Keep that identity attached through reference study, generation, refinement and export. Check permitted uses separately for conditioning, retained context, model adaptation and distribution. Check four things separately: that the file is intact, that it is genuine, that it may be used in this role and that it suits the brief. A matching hash answers only the first: the file is the one that was recorded. Ask the relevant owner to confirm whichever of identity, permitted use and suitability these checks leave unsettled.

For a refinement, identify the source frame and the features the treatment must preserve. Mark which transformations may change composition, identity, geometry or palette. If a source or treatment is unavailable, return to the owner before substituting it. A text-only fallback changes the production route and needs the brief's explicit allowance.

## Check one run in the application that produces it

Identify the selected workflow, engine, models, node set, environment, inputs, parameter and seed policy and output limits. Identify where the run actually executes and who owns the credentials, holds the sources, stages the run and can cancel it. Keep the application's credentials out of prompts, files, logs and run records. A workflow can be proposed, or even validated, and still have no provider that can run it. Inspect the actual model and input references and require a permitted route before anything takes effect. Before running, check the current rights, brief and required owner facts against their owning records. If permission has expired or been withdrawn, or a necessary fact cannot be established, leave that input unused. Check a replacement for the same intended use.

Use isolated, synthetic or rights-cleared inputs to try the pre-run checks and the whole path from request to recorded result. Include changed source bytes, an unavailable or ambiguous model, a failed or interrupted run, and partial output acquisition. A dry run proves the checks it reaches. When the run goes through the application's own route, keep the submitted graph or equivalent request, the resolved inputs, the recorded seed, the identity of each output, the failure state and the chain of any retries. Check the actual outputs the run record points to. Separate reproducible inputs from an observed reproduction and declare nondeterministic steps or allowed variation.

When the runner can retry or cancel, verify the exact run identity and native read-back under an uncertain response or a race with completion. Rehearse restart, removal of runtime state and replacement of a provider against the required custody. The owning application defines the request, effect and recovery contracts and owns its records.

## Carry the reviewed output to its destination

Keep the workflow definition, the accepted request, the run record, the human review of the asset and the export record as separate records, using the owner's schemas. The reviewer sees the exact output and original source roles. Record craft, factual fidelity, rights, disclosure and destination as separate checks. Refer factual claims, catalogue state, canon or likeness authority to the appropriate owner. A run result does not change them.

Tie each export to the approved review, the exact derivative, its destination and the required disclosure. Use the application's own export path and inspect the exact derivative for embedded prompts, graphs, source identifiers or other metadata beyond the destination's permitted fields. Keep the original and the internal record of where it came from under their retention rules. Check the derivative again after stripping or re-encoding, and tie the verified bytes to the export record with the required disclosure.

Before export, recheck the review and the sources, permissions, facts and approvals it rests on. If a source, permission, depicted fact or approval is withdrawn or replaced, block dependent future runs or exports and flag retained outputs for owner review. Leave unrelated outputs on their own records. Publishing is its own decision in the owner's system; check the published result there afterwards.

Keep requests, run IDs, outputs and recovery history in the application’s existing production records. Put the review and export result there or in the requested reply; do not create a separate account of the agent’s work.

For a production review, assess the proposed workflow or exact saved output with the independent design review method. If the route cannot run, identify its missing prerequisite and continue the checks the supplied material supports. Compare the actual run record with the output, and judge the image against its source roles and intended placement. State which conclusion remains open when independent review or a check of the result in the application is unavailable. Return the exact candidate, checks run, observations and unrun checks in the existing production record or reply, carrying forward existing approval and identifying any remaining owner decision for execution, export or publication.

## Before handing off

- [ ] Does the reviewed candidate correspond to the supplied source roles and production inputs?
- [ ] Does the run record identify the actual output, with any uncertain result left open?
- [ ] Does the exported image work in its intended placement?
