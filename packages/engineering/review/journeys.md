+++
description = "Trace a person’s or agent’s journey through interrupted replies, staged changes, restored links and competing writes to find races, lost changes or missed permission checks."

[task]
roles = [{ scope = "local", resource_id = "review" }]
outputs = ["In the reply: the promise, relevant states and paths, concrete mismatches and what was read or run."]
+++

# Check a journey for races and lost changes

A journey is the path one actor takes to a result: a person using an interface, or an agent calling a tool or an API. Start with a promise that actor can observe and the code or observations you have for checking it. Trace the relevant states, who owns each one, permitted transitions and visible outcomes. Follow competing and interrupted paths alongside the ordinary journey. Look for ambiguous ownership, lost or repeated transitions, and outcomes the supplied code or observations cannot reach.

## Find which system commits the result

For each consequential transition, note in your working analysis who acts, the revision or state it starts from, the guard it needs, the request or occurrence identity, and the component that can commit the next state. Distinguish accepting a request, durably committing it, delivering a response, displaying a derived view and independently reading the result back. Determine which event the caller actually observed.

Where the code permits them, trace a competing write between validation and commit, duplicate delivery and a lost reply after a possible commit. Identify which condition must be checked again, how replaying the same request finds its original result, and how reuse of its identity with changed content is rejected. If the result is unknown, identify the read from its owner that can settle it before recommending a retry. A refreshed display settles the outcome only when it shows the committed result from its owner, and the same holds for a tool result returned to an agent.

## Verify delayed responses after the view changes

Open order A, then B. Hold A’s response until B settles. Which order does the screen show and which would a pending approval affect? Repeat after returning to A. The old response now has the right order number. What distinguishes the two visits?

Trace each request to its record and the visit allowed to use the result. If one visit can issue several requests, check the ordering rule when an older one finishes last. Include a current reply as a control. In a permitted test, deliver an old success and an old failure separately, even if the client tried to cancel them.

Check selection, visible data, errors and pending state. An ineligible result must leave the current view and its pending work alone. Inspect the identity and parameters of any follow-up request. Retain the earlier result under its original identity if the contract requires it. A mock can show client handling. Establish cancellation, access and durable effects with the system responsible for each. In a permitted approval test, inspect the submitted identity and read both orders from their owner.

## Verify captured inputs and staged completion

If the interface clears or reuses an input, trace the selected items from the event through a deferred update. Inspect identities and counts after single, multiple, empty, cancelled and repeated selections as supported. Apply the product’s rule for duplicates. A synthetic delay can test retention. A complete upload claim needs the actual application and browser.

Does Apply commit everything together or permit a partial result? Compare readiness, activation and committed items for complete, empty, missing and invalid assignments. Remove an item after readiness. Include a busy or late completion where relevant. Inspect the handler separately from the button. A permitted direct probe can expose a bypass even when the button blocks the click. Check what changed, what remains staged and whether the user can correct it. Verify service permission and persistence separately.

## Check a link and the state it restores

Which path, query and fragment fields may address a record or select a view? Check the route before loading or changing data. A URL supplies neither authority nor proof of origin. Keep transient inputs and private payloads out of shared links.

Compare the emitted link with direct navigation. Try unknown keys, repeats, unsupported values and combinations valid only in another view. Include a saved record with a conflicting selector and a link that depends on an absent local draft. Check acceptance, refusal and normalisation against the declared rules.

Read the address, displayed selection and resulting requests separately. Check copied links, permitted logs and referrers for private values. A router fixture can show parsing. Check history in the browser, cross-session sharing in a fresh session and access with the system that enforces it.

## Follow the permission check along every route

Start with the actual permission record required for the action. Establish its owner, resource, current revision or generation and purpose. Follow each route that can reach the action: browser or client, a tool or API call, direct service entry, queue, worker and background trigger. Check permission before each route exposes protected state, commits a change, queues work or passes data to an outside action. If permission can change while work is queued, check it again at execution.

Hold the request and other inputs fixed, and compare a current permitted record with three cases: a missing record, the same local identifier under another owner or scope, and a record from an older generation that has been replaced. Observe the response, state change, queue submission and downstream call separately. A browser refusal, service credential and matching identifier establish different facts; follow each to the action it actually governs. If a worker or generator is intercepted for testing, say where the observation stops.

In the reply, give the promise, the states needed to explain it, supported and unsupported paths, and each mismatch with its source or observed result and the earliest transition that breaks the promise. Source reading can establish a possible path; a run establishes what happened in its tested environment. This audit ends with the diagnosis. Repairs and release follow their own task and permission.
