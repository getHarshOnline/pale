+++
description = "Use it to exercise a figure in the page that uses it, with its inputs, preference changes and fallbacks."
uses = [{ scope = "local", resource_id = "figures" }]
see_also = [{ scope = "local", resource_id = "access/motion-accessibility" }, { scope = "local", resource_id = "figures/map-input" }]

[guide]
exposure = "internal"
+++

# Exercise a figure in the page that uses it

## Inspect the consuming region

Reach the real page by its path and exercise the affected inputs and fallbacks. Check the original failing case, the supported preference changes, mounting, leaving and returning, and losing and restoring the relevant capability, such as script or the graphics context. Observe performance alongside composition and actual semantic output. Flashing and rapid luminance changes need the applicable safety criteria; a general preference setting does not establish that they are safe.

Report each kind of observation on its own: source checks, an isolated specimen, rendering in the page that uses the figure, input behavior, creative judgment and the owner's approval. A shader that compiles tells you nothing yet about whether the figure explains, is accessible or does its job in the page. Correct the owning shared source and recheck its actual consumers; avoid an expanding checklist that goes beyond the actual change.

| Check | What establishes the result |
| --- | --- |
| Purpose and reuse | Name the role in this page; reuse keeps the intended identity or relation instead of repeating a false claim. |
| Removal | Every fact and access path survives; the selected expressive contribution is perceptible when restored. |
| Payload | Compare values, units, dates, source, status and destinations with their owner; inspect what apparent thickness, scale or order implies. |
| Spatial allowance | The actual crop and overflow fit the region's selected role and the adopting system's permissions. |
| Still and reduced form | Each is deliberately composed, carries the same relationship and avoids an arbitrary paused frame. Change preferences during use as well as before mount. |
| Dark and narrow forms | Ground, light, crop and controls remain composed beside the surrounding page; an inversion or shrink alone is insufficient. |
| Capability failure | Block script or graphics where those fallbacks are promised; also exercise initialization failure and context restoration. The still and semantic alternative remain useful. |
| Input and clocks | A bound response, one tied to the input's position, gives the same picture whenever the input settles in the same place, with any separate clock held fixed; a played response, one that runs toward a rest, reaches the rest the design intends. Test reversal, leaving, cancellation and zone borders. |
| Access and disclosure | Keyboard and supported touch paths reach meaningful states and real links; informative alternatives survive mount. Keep useful attribution and qualifications, with internal production notes at their owner. |
| Cost and lifecycle | Measure the busiest view, mounting and first start; observe offscreen and hidden suspension, reentry and resource cleanup. |

Mark each relevant result passed, failed, blocked or not run in the existing review. Look at a capture before using it to say how the figure looks. Record rapid luminance changes and assess the applicable flash criterion through [Keep the task available when motion changes](../access/motion-accessibility.md); an informal frame-step or reduced-motion preference alone cannot certify safety.

## Worked example

Open the real page and read its fallback before the figure mounts. Drag both directions, navigate by keyboard, change motion preference, then scroll away and back. Compare the visible state, labels and memory use. Force the supported failure in a test browser. Record which run checked the restored drawing, which checked the access path and what still needs a person to assess its design.

## Sources

- [WAI complex images](https://www.w3.org/WAI/tutorials/images/complex/) and [decorative images](https://www.w3.org/WAI/tutorials/images/decorative/): decide what must be described and what should stay silent.
- [Pause, Stop, Hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html): conditions and exceptions for automatically moving or updating content.
- [Three Flashes or Below Threshold](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html): flash frequency, area and luminance criteria.
