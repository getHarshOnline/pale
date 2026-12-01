+++
description = "Use it to compare an action, its slot and its destination against the owner's placement decision in the output under review."
uses = [{ scope = "local", resource_id = "local-build" }]

[guide]
exposure = "internal"
+++

# Check actions in their intended page slots

Start from the owner's decision about where an action goes: the publication, the page or family of pages, the slot, the action and its destination. A link in shared navigation or the footer gives pages the route. Making that link an inline prompt, a reading-rail action or a closing action needs its own placement decision. Keep exceptions at their approved scope. Before changing a slot, trace its selection, template inheritance and component defaults.

In the output under review, compare action, slot and destination independently. Test a page requiring the prominent action, one retaining ordinary navigation while excluding the prompt, and each approved exception. Check neighbouring pages sharing the template or link for unintended effects. Preserve route behaviour, including address mapping and the difference between opening a message and starting a booking flow.

In the review, distinguish required, excluded and unresolved placements. A page family missing from the output has not been seen rendering. Name the list of output files and the placement decisions you checked them against. Use the browser for prominence or interaction claims that generated structure alone cannot establish.

## Worked example

Two page families share a booking route in navigation, but only service pages should show an inline prompt. Inspect a service page, a reading page retaining the navigation link and any explicit exception. Compare visible action, position and destination. A link that opens an email cannot establish a working booking flow.
