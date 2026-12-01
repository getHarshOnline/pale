# Compare artifacts for the claim being checked

## Compare a rebuild with the saved original

Keep the original, exact rebuild inputs, renderer and options identifiable. Decide the required comparison before running it. Matching hashes of the complete files establish that the bytes are identical. A comparison of extracted content needs to state how it was extracted and what it covers. For visual equivalence, render both with the same settings and identify pages, viewports or states inspected. Check destinations, internal references, accessibility structures and interactions when the claim depends on them.

Change each layer the check claims to cover on its own. Metadata can change bytes without changing appearance; graphics can change while extracted text matches; a link target can change while its wording and appearance remain identical. In the result, distinguish these comparisons and uncovered layers. A rebuild that looks the same keeps its own identity and origin beside the original.

## Find why two builds differ

Start each run in fresh output with the same declared inputs, versions and environment. Compare file inventory and bytes. Compare rendered model, content, assets and navigation where they can diverge independently. Trace differences to source, time, randomness, undeclared environment, iteration order or an incomplete cache key. When a template promises stable order, try the same unordered object with a different key order.

For an intentional change, compare the affected layer. Identical screenshots leave links, reading order and metadata unchecked. Different bytes can preserve those layers, but a byte-stability requirement still needs a byte comparison. Inspect machine-facing output such as sitemaps or search indexes when affected. When the candidate differs only in the layer the change was approved to touch, say so, name the layer and state the conditions under which that holds.

## Worked example

Two exports look identical but a link leads to a different address. Compare rendered pages for appearance and extracted destinations for behaviour. A metadata edit can change the digest without changing text or appearance. Report each tested layer and keep both artifacts identifiable.
