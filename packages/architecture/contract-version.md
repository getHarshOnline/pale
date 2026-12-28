+++
description = "Verify the published schemas and dependencies a consumer pins, including excluded profiles."
see_also = [{ scope = "local", resource_id = "contracts/identities" }]

[guide]
+++

# Check the contract version before integration

<a id="check"></a>

Use this check before a consumer integrates a contract, so that it builds against the schemas the owner actually published. Identify who publishes the contract, its immutable manifest, and the version and content hash of each schema. Use the manifest to verify membership, ownership, transitive references and required publication fixtures. A field sketch or locally generated replacement cannot substitute for a publication the owner has not supplied.

For each consuming task, select the schema subset and every transitive definition its validator reads. Identify each dependency's publishing owner and revision. Validate in the real consumer the exact bytes you checked against the manifest. Keep the publisher's manifest, the subset the consumer selected and the runtime binding apart.

Test resolution and validation in a clean environment with the service absent. Include a wrong owner, altered bytes and missing or substituted transitive definitions. Report the pinned version and conformance results separately from deployment readiness, authentication, live execution and effects. Those later claims need observations from their responsible systems.

### Check a staged release's profile with its excluded branches absent

For a staged release, identify the published profile, entry points and included and excluded branches. A field optional within this profile differs from a field belonging only to another profile. Excluded behaviour must not enter through a shared envelope, default, optional field or legacy ID. Its permissions, publication and validation remain separate requirements.

Run the selected path with deferred schemas, bindings and services absent. Test a valid selected record, a complete sibling record, a selected record with one sibling-only field and a partial or mixed binding. Keep each negative input valid until the intended rejection point. Recompute fixture signatures or hashes so an integrity failure cannot masquerade as profile rejection. When the producer can emit the selected record, inspect its actual bytes as well as the consumer's decision.

Observe request acceptance, saved state and diagnostic or scoring output separately where provided. A refused branch must leave behind no state or result of its own. Passing the selected path leaves the deferred branch untested. The owners define record families, exclusions, permitted diagnostics and later publication requirements.

Compare the obligations on each side. Which were added, changed, withdrawn or renamed? A renamed field may still carry the old promise. Follow it into the consuming check. If two pending changes settle that promise differently, resolve their order with the owner before accepting either account as current.

## Before handing off

- [ ] Confirm which contract version the consumer actually loads.
- [ ] Check the required path with the declared providers present and missing.
- [ ] Keep an unimplemented required branch open.
