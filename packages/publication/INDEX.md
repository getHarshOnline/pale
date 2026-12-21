# Publication

Package ID: `pale.publication` · [Manifest](package.toml)

Write and adapt articles and documentation, check claims and voice, prepare media, and inspect a local publication build.

Find the title or path without `.md`. Read the shared guides and those for your use. An internal guide supports another entry. A workspace selects exported uses.

## Guides

- [Adapt content across media](<adapt-media.md>) · `adapt-media` <a id="method-adapt-media"></a>
  Adapt content across the requested media while preserving claims, evidence and voice.
  - Uses · guide, task
  - Read first: [Preserve meaning across presentations](<../design/presentation.md>).
- [Check a reference in editing and published output](<references.md>) · `references` <a id="method-references"></a>
  Check a reference through editor navigation, incoming-reference search and the actual reader destination.
  - Read as needed: [Write for the reader's actual job](<documentation.md>).
- [Check the media version shown in a publication](<media.md>) · `media` <a id="method-media"></a>
  Check which media rendition a publication actually shows and whether it preserves the intended meaning.
  - Uses · guide, task
  - For the task, first read [Review the current design independently](<../design/independent.md>).
- [Check what the reader can infer at each stage](<reveals.md>) · `reveals` <a id="method-reveals"></a>
  Check what a first-time reader can infer from a clue or reveal before seeing later answers.
- [Compose content from accepted sources](<write.md>) · `write` <a id="method-write"></a>
  Compose content from accepted sources for a defined reader, purpose and medium.
  - Uses · guide, task
  - Read first: [Write so the reader can act on the answer](<clear-writing.md>).
  - Read as needed: [Write an article from its sources](<articles.md>), [Write for the reader's actual job](<documentation.md>), [Develop a voice profile from original work](<voice-profile.md>).
- [Develop a voice profile from original work](<voice-profile.md>) · `voice-profile` <a id="method-voice-profile"></a>
  Develop a voice profile from owner-approved original work and test it against further examples.
- [Find the owner of a publication change](<change.md>) · `change` <a id="method-change"></a>
  Find whether a publication change belongs in its source, workspace, theme or engine, then check the affected output.
  - Read as needed: [Inspect an interface in its rendered context](<../design/inspect.md>), [Change code so it fits](<../engineering/change.md>), [Choose the checks for a local publication build](<local-build.md>), [Compose content from accepted sources](<write.md>).
- [Keep the reviewed asset through storage and selection](<reviewed-media.md>) · `reviewed-media` <a id="method-reviewed-media"></a>
  Check that archive installation or asset selection uses the bytes actually reviewed and accepted.
- [Review an editorial draft](<edit.md>) · `edit` <a id="method-edit"></a>
  Review a draft for its reader, source support, clarity and depth; use specialist checks when the question needs them.
  - Uses · guide, task
  - Read first: [Write so the reader can act on the answer](<clear-writing.md>).
  - Read as needed: [Write for the reader's actual job](<documentation.md>), [Check what the reader can infer at each stage](<reveals.md>), [Keep the reviewed asset through storage and selection](<reviewed-media.md>), [Review how a draft depends on its sources](<../research/source-expression.md>), [Check the evidence for a proposed source use](<../research/source-rights.md>).
- [Write an article from its sources](<articles.md>) · `articles` <a id="method-articles"></a>
  Develop a long-form argument from its sources for the intended reader.
- [Write for the reader's actual job](<documentation.md>) · `documentation` <a id="method-documentation"></a>
  Write or review documentation for the reader’s actual job, keeping prerequisites, examples and next steps connected.
  - Read first: [Write so the reader can act on the answer](<clear-writing.md>).
- [Write so the reader can act on the answer](<clear-writing.md>) · `clear-writing` <a id="method-clear-writing"></a>
  Write directly for the reader, preserving reasoning and examples.

## Tasks

- [Adapt content across media](#method-adapt-media)
- [Check the media version shown in a publication](#method-media)
- [Choose the checks for a local publication build](<local-build.md>) · `local-build` <a id="method-local-build"></a>
  Choose what to check in the build and its output.
  - Uses · guide (internal), task
  - For the task, first read [Establish what actually ran](<../engineering/execution.md>), [Check a reference in editing and published output](<references.md>).
  - Read as needed: [Check actions in their intended page slots](<build/actions.md>), [Compare artifacts for the claim being checked](<build/compare.md>), [Check assembled documentation and generated reference](<build/documentation.md>), [Match a preview to its built files](<build/preview.md>), [Check the bibliography in the rendered document](<build/references.md>), [Check resources through the actual build and renderer](<build/resources.md>), [Check every build stage and cached input](<build/stages.md>), [Check material that must stay out of the output](<build/withheld.md>).
- [Compose content from accepted sources](#method-write)
- [Review a site's search visibility](<search.md>) · `search` <a id="method-search"></a>
  Review current evidence for a defined search-visibility question.
  - Uses · task, role
  - Read first: [Form an audience hypothesis from discovery evidence](<../research/audience.md>).
  - Read as needed: [Compare changes separately and together](<../evaluation/compare.md>), [Review an editorial draft](<edit.md>), [Compare new evidence with an accepted baseline](<../research/updates.md>).
  - The task can call on the role on this page.
- [Review an editorial draft](#method-edit)

## Roles

- [Review a site's search visibility](#method-search)

## Stacks and tools

- [render-local](<render-local.toml>) · `render-local` <a id="method-render-local"></a>
  Render the requested publication locally and return the renderer’s result record.
  - Uses · tool recipe

## Policies and other resources

- [build-policy](<build-policy.toml>) · `build-policy` <a id="method-build-policy"></a>
  - Uses · capability policy

## Other supporting resources

- [Check actions in their intended page slots](<build/actions.md>) · `build/actions` <a id="method-build/actions"></a>
  Use it to compare an action, its slot and its destination against the owner's placement decision in the output under review.
  - Uses · guide (internal)
  - Read first: [Choose the checks for a local publication build](<local-build.md>).
- [Check assembled documentation and generated reference](<build/documentation.md>) · `build/documentation` <a id="method-build/documentation"></a>
  Use it to identify the reader's job and the destination and expected contents of each authored or generated output.
  - Uses · guide (internal)
  - Read first: [Choose the checks for a local publication build](<local-build.md>).
- [Check every build stage and cached input](<build/stages.md>) · `build/stages` <a id="method-build/stages"></a>
  Use it to list each required build stage and child job and check its own diagnostics, rather than inferring success from the final artifact.
  - Uses · guide (internal)
  - Read first: [Choose the checks for a local publication build](<local-build.md>).
- [Check material that must stay out of the output](<build/withheld.md>) · `build/withheld` <a id="method-build/withheld"></a>
  Use it to inspect every place generated material can appear, including pages, metadata, search, feeds and downloads, for content the owner withholds.
  - Uses · guide (internal)
  - Read first: [Choose the checks for a local publication build](<local-build.md>).
- [Check resources through the actual build and renderer](<build/resources.md>) · `build/resources` <a id="method-build/resources"></a>
  Use it to trace each declared resource from its reference to the bytes the renderer loads, including dependent resources such as a stylesheet's fonts.
  - Uses · guide (internal)
  - Read first: [Choose the checks for a local publication build](<local-build.md>).
- [Check the bibliography in the rendered document](<build/references.md>) · `build/references` <a id="method-build/references"></a>
  Use it to check the bibliography with clean auxiliary state and fresh diagnostics, not a processor's success alone.
  - Uses · guide (internal)
  - Read first: [Choose the checks for a local publication build](<local-build.md>).
- [Compare artifacts for the claim being checked](<build/compare.md>) · `build/compare` <a id="method-build/compare"></a>
  Compare artifact bytes, content, appearance or interactions according to the claim being checked.
  - Uses · guide (internal)
  - Read first: [Choose the checks for a local publication build](<local-build.md>).
- [Match a preview to its built files](<build/preview.md>) · `build/preview` <a id="method-build/preview"></a>
  When a screenshot, interaction check or review must refer to one local output, especially while a watch process can rebuild it.
  - Uses · guide (internal)
  - Read first: [Choose the checks for a local publication build](<local-build.md>).
