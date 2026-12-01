+++
description = "Check which media rendition a publication actually shows and whether it preserves the intended meaning."

[guide]

[task]
uses = [{ scope = "external", resource = { package_id = "pale.design", resource_id = "independent" } }]
outputs = ["In the review: placement and rendition identities, render observations and independent visual findings.", "Missing destination observations and pending owner decisions."]
+++

# Check the media version shown in a publication

A publication can show a different rendition from the one that was reviewed. Use this to check which one the reader actually gets and whether it keeps the intended meaning.

## Identify the asset and placement

In the placement review, identify the destination, the slot, the source asset's revision, the permission for this use and the review of the asset. State its role in the surrounding content. Keep original, derived renditions and placements separately identifiable. A crop, encoding, poster, caption or fallback has its own identity. Specify permitted variants and transformations, conditions that choose them and meaning or detail that must survive.

## Inspect what the reader receives

Use authorised tools for build and destination observations.

Follow build and theme or player configuration to the generated resource address. In a fresh destination context, inspect the resource actually selected, its bytes or system identity, selection conditions and surrounding presentation. An inventory can show that the intended asset exists while the page shows another valid rendition. Test a wrong available rendition and a missing intended rendition separately.

Choose conditions that can change this placement: viewport and density, controls and captions, reduced motion, disabled scripts or print. Check crop and alignment around the subject and whether fallback preserves required meaning. Include an asset that loads correctly but has important detail hidden by clipping or an overlay. Name the conditions you did not test. The owner supplies intended renditions, thresholds and destination-specific checks.

## Separate observation and acceptance

Give the independent reviewer the original brief and assembled placement. Tie findings to the tested build, rendition and condition. After a replacement, recheck the affected presentation, and keep each earlier observation tied to what it covered. Build output, visual acceptance, permission for the use and a look at the published result each answer a different question. The publisher owns selection, release and its record.

## Before handing off

- [ ] Does the placed media match the approved asset and rendition?
- [ ] Was the actual player or reader view checked, including required fallback?
- [ ] Are the review result and open placement or approval questions clear?
