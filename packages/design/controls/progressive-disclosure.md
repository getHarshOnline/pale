+++
description = "Use it to put secondary detail beside the control that names it while the direct route stays available on touch, keyboard and pointer."
uses = [{ scope = "local", resource_id = "controls" }]

[guide]
exposure = "internal"
+++

# Reveal more without hiding the task

Put secondary detail beside the control that names it. Keep the direct route available on touch, keyboard and pointer.

Essential qualifications, required fields and the way forward remain available without a preview. A preview is a view of its destination, not a second place to invent or maintain claims. Preserve the direct destination on touch; provide a separate accessible preview action only where useful. For dismissal, persistence and hover and focus conditions, follow [Make the browser task accessible](../access/web.md), the accessibility guide these control pages build on.

Use built-in disclosure where it fits. Preserve relevant open state through local navigation; use an addressed page when nested disclosure becomes hard to follow. Do not impose an accordion that closes other answers unless the task requires that behavior. Keep required no-script reading and search paths working.

For a long ordered set, consider addressed pagination with a clear position and Back behavior. An editorial subset needs a clear link to the complete set. Explicit expansion can work when it preserves focus, reading position and a way back. Tables or code may need local scrolling rather than page-wide horizontal overflow. A wish to keep the first view short is no reason for infinite scroll or arbitrary truncation. Check where the reader lands after content grows.

## Worked example: preview a related article

Use the article title as a real link. A separate preview action can show an image and summary for a reader who wants them. Keep essential qualifications and the direct link available without the preview. Try keyboard dismissal, touch and a screen reader. If the preview obscures content, follow the hover and focus requirements for dismissal, persistence and pointer travel. If three disclosures must be opened to reach the answer, give it an addressed page instead.
