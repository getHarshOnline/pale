+++
description = "Review a draft for its reader, source support, clarity and depth; use specialist checks when the question needs them."
uses = [{ scope = "local", resource_id = "clear-writing" }]
see_also = [{ scope = "local", resource_id = "documentation" }, { scope = "local", resource_id = "reveals" }, { scope = "local", resource_id = "reviewed-media" }, { scope = "external", resource = { package_id = "pale.research", resource_id = "source-expression" } }, { scope = "external", resource = { package_id = "pale.research", resource_id = "source-rights" } }]

[guide]

[task]
outputs = ["In the review: actionable findings tied to passages and consequences.", "Unverified claims, source-use questions and remaining owner decisions."]
+++

# Review an editorial draft

Read the current artifact, original request and corrections, accepted sources and the reader's purpose. Reuse the existing brief and evidence. Check material claims, including whether an excerpt, teaser or destination makes sense alone. Settle separately which source this is, what the publisher chose, where the editor placed it and its intended route. Similar names or themes do not establish who owns the source.

Read as the audience would, without supplying missing explanation. Can the reader understand the claim, perform the task or use the reference at the required depth? Give concrete findings tied to passages, consequences and proposed corrections. Preserve useful examples, reasoning, voice and qualifications while removing process clutter. Shorter text alone cannot establish clarity.

For a material question about source dependence or permitted use, choose `source-expression` or `source-rights` from `pale.research`. Their findings serve different purposes; ordinary copy review need not invoke both. Send unresolved permission or ownership questions to the responsible owner, and leave the claims that depend on them open, whether or not a specialist check was chosen beforehand. Return which candidate you reviewed, the relevant findings, the claims or rights still unverified and the decision still needed.

Keep editorial review, local build checks and release approval distinct. When a claim depends on what is published now, ask the owning system for its action record, and look at the published result yourself.

Use [documentation guidance](documentation.md) for help, developer explanation or reference; [staged reader review](reveals.md) for reveal order, clues or first-read inference; and [reviewed-asset checks](reviewed-media.md) for archive installation or asset selection. Choose each for the question it answers.

## Before handing off

- [ ] Was the current draft read for its audience and purpose?
- [ ] Does each material finding identify a passage and consequence?
- [ ] Are specialist findings and owner decisions distinct?
