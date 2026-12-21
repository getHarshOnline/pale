+++
description = "Check a reference through editor navigation, incoming-reference search and the actual reader destination."
see_also = [{ scope = "local", resource_id = "documentation" }]

[guide]
+++

# Check a reference in editing and published output

A reference has to work in three places: the editor's jump to its target, the search for everything that points at that target, and the link the reader follows in the built output. Name the reference at the place it was written, the source set and its generation, the target it points to, and the publication or document output it is being built for. In the result, keep the inputs that were available for resolving references apart from the outputs chosen for generation. A shared input can resolve a sibling publication's destination even when only the referring publication is built.

Check each route separately:

- **Jump from the editor:** start at the actual occurrence, open the target declaration or anchor it resolves to, and note which source it is in and where. Say how positions are counted and how precise they are. A range covering a construct may locate it without identifying the editable token.
- **Find affected references:** start at the resolved target and query incoming occurrences in the chosen corpus. State whether the declaration is included and preserve each source revision and range. Treat absence as a finding only when results are complete for that corpus. Stale, refused, partial or limit-exhausted queries leave the question open.
- **Follow the reader's link:** use the actual build output and inspect the emitted address, target identity where available and fragment. Check how this output mode resolves aliases and base addresses. Where serving or interaction matters, follow the link in the intended presentation and observe the landing. Check the configuration, the generated link and whether the destination can be reached, each on its own.

An editor signed in to a private archive may see a page that public readers cannot open. For a public citation, follow the published link with the access a reader has. When the source is restricted, keep its private location out of public copy. Find a permitted reference that supports the claim or flag the gap for the publisher.

Try a link whose label and destination both look right. Did it open the edition that actually contains the quoted sentence? Then check a wrong route and a wrong fragment. Where overlays are supported, try a changed or missing target and an older source generation. After repair, check the corrected inputs through the owning tools. Keep editor, incoming references and reader findings distinct. Editorial relationships, editing rights and release decisions stay with their owners.

## Before handing off

- [ ] Does the editor resolve the intended target from the authored occurrence?
- [ ] Are incoming references complete for the checked corpus, or is the limit visible?
- [ ] Does the actual reader link reach the intended destination and section?
