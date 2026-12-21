+++
description = "Exercise the requested browser task in its agreed test environment, including behavior, visual state, accessibility and privacy."

[task]
uses = [{ scope = "external", resource = { package_id = "pale.engineering", resource_id = "web" } }, { scope = "local", resource_id = "user-task" }, { scope = "local", resource_id = "inspect" }]
roles = [{ scope = "external", resource = { package_id = "pale.engineering", resource_id = "testing" } }]
outputs = ["Scenario results and relevant captures in the maintained test output or existing review.", "Product failures, environment limitations and unobserved outcomes stated in the reply."]
+++

# Check a user task in the browser

Use this to check that a person can complete a task in the browser. Start by stating the claim, meaning what you expect the person to be able to do there, then choose the permitted environment, the starting state, the user's path and the private data that must stay protected. Use the shared end-to-end, accessibility and relevant product guidance to select the checks that decide that claim. Keep intended and observed results distinct, and mark an unobserved step unknown.

Put scenario results and the conclusion in the existing test output, review or reply. Distinguish a product failure from limits of the environment or observation. This is a checking task: put product repairs on the product’s work list, keep persistent changes within the agreed scenario and leave release decisions with the owner.

Record the exact build, browser, viewport, input modality and presentation preferences. Check the user-visible result and focus, role or name when they carry the meaning. A browser accessibility tree is distinct from a screen-reader session. Simulated touch is distinct from physical touch. For an interaction that can regress silently, use a known-bad control or an exact prior failing observation. Keep each screenshot, state trace or record from the product's own service with the checkpoint it actually establishes.

## Check touch input and the settled result

Confirm the actual CSS viewport, input mode and relevant presentation settings in the session that exercises the journey. Use a route that can dispatch touch or a physical device. Record which route delivered the input, where it landed and the state it produced. A narrow viewport or coarse-pointer setting alone supplies no touch input.

For a swipe or drag, record the intended axis, starting and ending offsets on the relevant scroll surfaces, and the item selected at rest. Check selection and measured alignment before a follow-up tap. A selection marker can change while the target is still moving. When interruption is part of the claim, exercise it during travel and keep that result separate from the settled tap.

If the claim includes a scripts-off or other capability fallback, verify the fallback setting and exercise its own controls. Read back the resulting state and history where navigation matters.

Check that the capture route preserves the observed viewport, input mode and presentation settings. If capture changes a property that affects the claim, withhold that image as evidence. A verified viewport capture can support the states it shows. Full-page coverage and input delivery each need their own observation.

## Verify readiness, activation and outcome separately

Name the intended control and action, the input modality, and the earliest state in which the user should be able to act. Record whether the control is readable or perceivable, which target would receive that input, and which state permits it. For pointer input inspect the actual hit target. For keyboard input inspect the actual focus and activation semantics. A visible label can be covered, disabled or bound to an earlier state.

Send the actual input once, then identify what received it and which request, navigation or local transition it produced. Record submission, acceptance or pending feedback separately from the observed result. When completion depends on the service's own record, check that the record belongs to this exact request and shows its final state. Keep what the screen showed and what the service recorded in separate fields. A successful response, animation or status label alone cannot establish durable completion.

Exercise a readable but unavailable control, an intercepted input and a delayed or mismatched result when those failures affect the claim. Hold or release the relevant state deterministically and observe each checkpoint in order. A harness that waits or retries can move the action past the window under test. Record that behavior when it happens and qualify only the input and outcome actually observed.

### Verify delayed responses after the view changes

Open another order while a reply is pending, then return to the first order. When the old reply arrives, check which order, error and pending indicator the person sees. Which order would the next action affect? For a race, a lost selection or a link that opens the wrong record, trace the application using Engineering’s journey review (`pale.engineering:review/journeys`).

## Verify captured inputs and staged completion

Choose files, let the input reset and inspect the retained items. Change the selection after Apply becomes available. Compare what the button promises with the items actually committed and what the person can still correct. Use the shared web guidance for event capture and validation.

## Check a link and the state it restores

Follow the emitted link in the same tab, on reload and in a fresh session where relevant. Check the final address, selection and visible state. Check the browser’s history and verify access with the service that enforces it. Keep private values out of shared links.

## Verify search discovery through to its destination

When the claim includes a search palette or navigation catalog, follow one intended entry from inclusion through query matching, presentation and activation. An entry in source can still be filtered out before indexing. Distinguish intentional exclusions from missing discovery. Use the owner's labels, synonyms and category policy; a successful exact-label query alone does not establish the promised vocabulary coverage.

Exercise the relevant keyboard and pointer paths. Read back the resolved resource, selected view and section after loading settles. Compare same-page activation, cross-page navigation and a copied or fresh-tab link when offered. Router-local state may activate a tab without surviving URL sharing or reload; verify that difference against the declared contract. Reuse the link checks above rather than treating a changed address as a reached destination.

For entries that perform an action, verify the currently registered handler, unavailable feedback and remount or cleanup behavior when relevant. As with activation above, check separately that the action was dispatched and that it completed durably. Use synthetic checks for pure index or registration rules, and the actual browser for focus, scrolling and navigation. Catalog contents, ranking, exclusions and the actions behind each entry stay with the consuming product.

## Before handing off

- [ ] Did the real browser task reach its intended result at the relevant addresses and states?
- [ ] Do return, failure and retry paths work where required?
- [ ] Does the conclusion name the behaviors and platforms actually observed?
