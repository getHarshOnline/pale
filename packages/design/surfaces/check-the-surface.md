+++
description = "Use it to test whether translucency and texture earn their cost over moving content, and to make the fallback legible."
uses = [{ scope = "local", resource_id = "surfaces" }]

[guide]
exposure = "internal"
+++

# Test translucency and texture where content moves

## Make translucency and texture earn their cost

Understand what a translucent layer must reveal and why that relationship helps the task. Where the project separates functional layers from content layers, keep that distinction, and take the material names, the number of layers and where translucency is allowed from the project rather than from another system. Inspect the actual stack. Several transparent layers can muddle boundaries, amplify filtering work and make text depend on an unpredictable background.

Make the fallback legible and useful before relying on blur. Measure the actual composited foreground and ground at the limiting content, including what can scroll or move beneath the layer. A calm screenshot is insufficient when busy content can pass underneath. Increase suitable fill density or change the construction before weakening a required contrast target. Texture under running text and a bright active glow need their own relevant measurements; a palette swatch does not establish the final result.

When a backdrop effect appears absent, inspect what it can actually sample. The [backdrop-filter reference](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/backdrop-filter) describes the nearest backdrop-root boundary, including ancestor opacity, filters, masks and related properties. Diagnose the selected renderer and ancestor stack rather than increasing blur indefinitely. Keep its affected area as small as the intended surface permits and profile the real operation.

A scroll-edge treatment can express content passing underneath a floating surface; a permanent divider may serve a different accepted hierarchy. Do not replace either mechanically. Verify the intended top, scrolled and returned states. A newer query or filtering feature needs real compiler and browser support and a useful fallback, so check the rendered result as well as the source syntax.

## Make surface and state faults visible

Inspect each material where it meets another. Read text and controls against the actual plate, image or translucent composite and see what changes with the dim grade. Compare both directions of a dialog's motion. The plane can arrive through coordinated clarity, scale, depth and opacity, but the input and reading order should remain available through the transition. Reduced movement can use a direct material or light change.

On a sticky control, compare the resting edge and the case when content scrolls beneath it. Densify the edge only as needed to keep the layers legible. Test a light edge in grayscale and force reduced transparency. A frame with a permanent line, a tinted glow behind static type, or two translucent planes that hide labels calls for a different surface treatment before changing the type size.

## Worked example

A floating tool crosses a heading and then a photograph during scroll. Check the least readable text pair under each part. If blur appears absent, inspect the nearest backdrop root. An ancestor’s opacity or mask can isolate the sample. Try a more opaque fallback and measure both the reading result and the area that needs a filter. At the top of the page, compare the intended clear edge with the scrolled edge, then return to the top.
