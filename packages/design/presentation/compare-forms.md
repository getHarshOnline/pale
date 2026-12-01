+++
description = "Use it to check what the reader receives in each affected form, with expected facts sourced independently of the template that renders them."
uses = [{ scope = "local", resource_id = "presentation" }]

[guide]
exposure = "internal"
+++

# Check what the reader receives in each form

Use this when a change affects how a fact reaches the reader. The same fact can appear as a row, a preview, an inline reference or a full page. A compact form can leave out context, and whatever figure, unit, source or status it shows must still match the account that owns the fact.

## Verify what the recipient receives

Choose the affected forms and supported conditions from the change and its acceptance criteria. For consumers the change does not touch, keep the earlier results that are still valid. Source the expected facts independently from the selected payload or owning account, rather than constructing expectations with the same template that renders them. Normalize only the transformations the source permits.

Inspect the actual output at the level of the claim. Source markup can show that text was emitted; visible browser output can show whether a stylesheet hid it; accessibility inspection and real input have their own coverage. Compare machine-readable values and structured relations with the visible claims where both are delivered. Hidden canonical text or `textContent` alone cannot prove that a reader saw a qualification. An accessible name is not a substitute for the whole visual or interaction judgment.

Use `innerText` from a rendered container when the question is what text its layout presents, and inspect accessible names separately. Do not query an arbitrary hidden node and treat its returned string as visibility evidence: for an element that is not being rendered, `innerText` can return its text content. Nor does a matching string prove sufficient contrast, absence of clipping or that an overlay leaves the text readable. Inspect the rendered view and the relevant input path alongside extraction.

Check that no presentation introduces a new figure, strengthens status, loses a unit, changes a destination or attaches a qualification to the wrong object. Where emphasis could imply a comparison or alter comprehension, inspect the neutral and intended treatment. Test missing-field records and the capability conditions the product actually supports. A bounded source correction needs only the forms and conditions it affects.

Before you rely on a comparison to decide a result, feed it a known-bad case or a deliberately altered output for the fault it is meant to catch, and see it fail; this can expose a check whose expected values came from the template it is checking. Once it has failed correctly, keep relying on it while its inputs and the check itself remain valid. An ordinary test that passed still counts as run, even if you did not plant a fault for every scenario. When the fault lies in a shared transformation, or in the shared anatomy that an object's row, preview and page are built from, fix it once and follow it to its actual consumers. Record what the checks covered and anything you did not observe, and keep the owner's acceptance apart from what the structure and the rendered page show.

## Verify the same information in forms that can legitimately differ

Choose a fixture whose fact, unit, source, scope and status matter and are known independently of the render. Emit it as the forms used by the change, such as a row, a preview, an inline reference and a full artifact. Compare the amount of context each form can omit without changing the claim. Verify that two adjacent values still read as separate measurements when their grid stacks. Check a missing date, an unknown unit and a closed or superseded status instead of only complete records.

Inspect both the reading surface and the structured output. A date known to the month should not acquire a day in metadata. A value known to one decimal place should not gain implied precision elsewhere. Compare the ordinary and accent-muted presentation when accent could alter the apparent relation. Plant one wrong unit or source in a fixture to see whether the comparison would catch it. Read the rendered relationship as well as matching its values.

Include two independent figures and their relation in the fixture, so the check can catch a ratio invented by layout as well as a changed number. Compare both directions: every required supplied field is present or appropriately linked, and every rendered figure, sample size, date and source has an authorized origin. An injected sample size tests a different failure from a missing unit. Record the failing field, form, identity, presentation state and context when those dimensions affect the result. A planted fault that the check catches shows it can catch that fault; it does not prove that every possible rendering fault is detectable.

## Worked example

Copy an item’s figure and source from the wide and narrow render. Compare the actual units and the qualification beside the number. Open the target from both routes, then run the script-off view. If a qualifier only appears in a hover overlay, move it to the form that supplies the claim and repeat the check.

## Sources

- [MDN `innerText`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/innerText): rendered text extraction, its distinction from `textContent` and the hidden-element exception.
- [W3C JSON-LD 1.1](https://www.w3.org/TR/json-ld11/): identifiers and typed relations when comparing a structured representation with its source and visible form.
