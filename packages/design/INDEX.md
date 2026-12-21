# Design

Package ID: `pale.design` · [Manifest](package.toml)

Carry meaning through design intent, shared roles and implementation into a rendered result. Develop brands, systems, interfaces, images and film through colour, type, layout, material and motion; inspect what the audience can perceive and do.

Find the title or path without `.md`. Read the shared guides and those for your use. An internal guide supports another entry. A workspace selects exported uses.

## Guides

- [Brand discovery](<brand.md>) · `brand` <a id="method-brand"></a>
  Interview the people behind a brand, attribute their answers and develop a coherent brandbook when the important questions are settled.
  - Uses · guide, task
  - Read first: [Carry meaning from the source to the rendered design](<design.md>).
  - For the task, first read [Start from the creative result the task needs](<creative-work.md>).
- [Carry a design through the web build](<web.md>) · `web` <a id="method-web"></a>
  Build or repair web templates, styles, modules and resource delivery with context-appropriate encoding, complete dependencies and measured performance.
  - Read first: [Carry meaning from the source to the rendered design](<design.md>).
  - Read as needed: [Make the browser task accessible](<access/web.md>), [Design motion that helps people use the interface](<animate.md>), [Make typography carry the intended meaning](<type.md>), [Find the source that should own a web change](<web/change.md>), [Render content in the appropriate output context](<web/content.md>), [Load the dependencies and assets the page uses](<web/dependencies.md>), [Render a floating layer with a legible fallback](<web/floating-layers.md>), [Use a view transition without losing navigation](<web/navigation.md>), [Measure a web performance problem where it occurs](<web/performance.md>), [Apply input states and transitions in CSS](<web/states.md>).
- [Check a task from entry to result](<user-task.md>) · `user-task` <a id="method-user-task"></a>
  Test a complete user task with isolated state, controlled waits and useful failure diagnostics; distinguish product failures from test and environment problems.
  - Read first: [Carry meaning from the source to the rendered design](<design.md>).
- [Check an image workflow from request to export](<image-workflow.md>) · `image-workflow` <a id="method-image-workflow"></a>
  Check an image workflow from the brief and permitted source uses through its actual run, reviewed output and destination-specific export.
  - Uses · guide, task
  - Read first: [Carry meaning from the source to the rendered design](<design.md>).
  - For the task, first read [Review the current design independently](<independent.md>), [Start from the creative result the task needs](<creative-work.md>).
  - Read as needed: [Make an asset that belongs in its destination](<assets.md>), [Choose and diagnose a generation method](<generate.md>).
- [Choose a visual direction from the actual brief](<art-direction.md>) · `art-direction` <a id="method-art-direction"></a>
  Choose a visual direction from purpose, audience, content, brand and constraints; explain the selected treatment and useful alternatives.
  - Read first: [Carry meaning from the source to the rendered design](<design.md>).
  - Read as needed: [Build a board that leads to decisions](<art-direction/build-a-board.md>), [Compare identities across the same design system](<art-direction/compare-identities.md>), [Give an identity a subject and a working form](<art-direction/derive-an-identity.md>), [Use a reference board to develop an open direction](<art-direction/develop-an-open-direction.md>), [Set the expressive range and pace of a page](<art-direction/expressive-scale.md>), [Frame the design problem before choosing a form](<art-direction/frame-the-brief.md>), [Judge the whole treatment at delivery scale](<art-direction/inspect-direction.md>), [Read the reference for the qualities it supplies](<art-direction/read-the-reference.md>), [Recognize unconsidered design choices](<art-direction/recognize-defaults.md>), [Turn direction into visible decisions](<art-direction/turn-direction-into-design.md>), [Choose color by role, perception and delivery](<colour.md>), [Compose meaning in space](<layout.md>), [Choose what material and light communicate](<surfaces.md>), [Make typography carry the intended meaning](<type.md>).
- [Choose and diagnose a generation method](<generate.md>) · `generate` <a id="method-generate"></a>
  Choose generation controls, diagnose image or footage defects and compare outputs with the requests and runs that produced them.
  - Read first: [Make an asset that belongs in its destination](<assets.md>).
  - Read as needed: [Choose what to hold while generating an edit](<generate/choose-what-to-hold.md>), [Combine structural controls without freezing the subject](<generate/combine-controls.md>), [Run and compare a ComfyUI graph](<generate/comfyui.md>), [Prepare and check a ControlNet map](<generate/controlnet.md>), [Prepare a Midjourney request and inspect the result](<generate/midjourney.md>), [Compare a generation hypothesis](<generate/plan-a-round.md>), [Read and compare a diffusion graph](<generate/read-a-diffusion-graph.md>), [Read the run that actually produced the asset](<generate/record-a-run.md>), [Write one generation request from its sources](<generate/write-a-request.md>).
- [Choose color by role, perception and delivery](<colour.md>) · `colour` <a id="method-colour"></a>
  Choose or repair color roles, perceptual relationships, gamut, states and light and dark palettes for the intended design.
  - Read first: [Make the browser task accessible](<access/web.md>).
  - Read as needed: [Build a perceptual ramp before assigning roles](<colour/build-a-ramp.md>), [Diagnose a palette in the running interface](<colour/check-the-rendered-palette.md>), [Choose a color space for the operation](<colour/choose-a-space.md>), [Compare color relationships on the page](<colour/compare-by-role.md>), [Tell lightness, brightness and chroma apart](<colour/compare-perception.md>), [Use APCA to diagnose a hard-to-read pair](<colour/contrast-apca.md>), [Measure contrast on the surface that people read](<colour/contrast-wcag.md>), [Apply color roles in CSS](<colour/css.md>), [Design the same roles for a dark room](<colour/design-a-dark-palette.md>), [Map a colour to its destination gamut](<colour/map-gamut.md>), [Assign ramp stops and derive control states](<colour/map-ramp-stops-to-roles.md>), [Make color one cue for a meaning](<colour/meaning-and-context.md>), [Store color tokens by job](<colour/token-roles.md>).
- [Choose what material and light communicate](<surfaces.md>) · `surfaces` <a id="method-surfaces"></a>
  Choose or repair surface depth, texture, translucency, scene light and state-bearing light, including their fallbacks and return to rest.
  - Read first: [Make the task accessible](<access.md>).
  - Read as needed: [Test translucency and texture where content moves](<surfaces/check-the-surface.md>), [Give surfaces a material and depth relationship](<surfaces/choose-a-surface.md>), [Separate a reflection from a state light](<surfaces/choose-reflection-or-emission.md>), [Keep light and state when the effect changes](<surfaces/without-travel.md>).
- [Compare expressive variants of an interface](<variations.md>) · `variations` <a id="method-variations"></a>
  Compare complete interface treatments while checking that content, access and behavior survive across presentations.
  - Read first: [Carry meaning from the source to the rendered design](<design.md>).
  - Read as needed: [Compare identities across the same design system](<art-direction/compare-identities.md>), [Give an identity a subject and a working form](<art-direction/derive-an-identity.md>), [Preserve meaning across presentations](<presentation.md>).
- [Compose a sequence people can follow](<films.md>) · `films` <a id="method-films"></a>
  Compose a film or visual sequence from its references, intended audience outcome, shot relationships, timing and delivery surface.
  - Read first: [Carry meaning from the source to the rendered design](<design.md>).
  - Read as needed: [Design motion that helps people use the interface](<animate.md>), [Make an asset that belongs in its destination](<assets.md>), [Edit the actual footage and sound](<editing.md>), [Record a real interface demonstration](<editing/record-a-demo.md>), [Compose and check a live visual region](<figures.md>), [Watch the delivered film and inspect difficult joins](<films/check-a-render.md>), [Make each page sequence readable on its own](<films/check-sequence-variants.md>), [Choose a construction for the visible change](<films/choose-a-mechanism.md>), [Decide what a sequence helps the viewer understand](<films/choose-a-sequence.md>), [Choose a sequence clock and placement](<films/choose-the-clock.md>), [Stage the action and protect the reading plane](<films/design-the-shot.md>), [Plan a shot from both ends](<films/frame-a-shot.md>), [Check and render a local HyperFrames composition](<films/hyperframes.md>), [Carry a reference mechanism into a sequence](<films/learn-from-a-reference.md>), [Cut between shots for a reason](<films/relate-shots.md>), [Edit a reader-driven sequence](<films/scrub-by-position.md>).
- [Compose and check a live visual region](<figures.md>) · `figures` <a id="method-figures"></a>
  Build an interactive figure, staged object or procedural region with accurate data, usable input, a complete fallback and controlled rendering.
  - Read first: [Make the browser task accessible](<access/web.md>).
  - Read as needed: [Deliver an authored animation with a controlled player](<figures/authored-players.md>), [Choose and budget a drawing layer](<figures/budget-a-scene.md>), [Exercise a figure in the page that uses it](<figures/check-a-field.md>), [Choose the relation between a live region and its page](<figures/compose-layers.md>), [Spend rendering work where the reader can see it](<figures/debug-the-drawing-layer.md>), [Keep data, models and decoration legible](<figures/drive-a-field-with-data.md>), [Keep a meaningful still and map input to the live region](<figures/map-input.md>), [Run and recover a WebGL drawing region](<figures/webgl.md>).
- [Compose meaning in space](<layout.md>) · `layout` <a id="method-layout"></a>
  Compose or repair hierarchy, grouping, density, spacing and alignment for the actual content.
  - Read first: [Make the task accessible](<access.md>).
  - Read as needed: [Check a layout on the rendered page](<layout/check.md>), [Tune density and the space between things](<layout/density.md>), [Use a grid and decide where to depart from it](<layout/grid.md>), [Set visual weight from meaning](<layout/weight.md>).
- [Design controls that work through the whole task](<controls.md>) · `controls` <a id="method-controls"></a>
  Design or repair controls, search, disclosure, drafts, recovery and consequential actions through the complete user task.
  - Read first: [Make the browser task accessible](<access/web.md>).
  - Read as needed: [Help people choose without unnecessary effort](<controls/attention-and-choice.md>), [Exercise a real journey through failure and return](<controls/check-a-journey.md>), [Choose where search and commands belong](<controls/command-entry.md>), [Keep focus and input working in search](<controls/command-focus.md>), [Explain what a search result can do](<controls/command-results.md>), [Keep a control understandable in every state](<controls/control-states.md>), [Help someone recover from a form or service failure](<controls/empty-and-error-states.md>), [Answer a press immediately and commit the intended action](<controls/press-and-commit.md>), [Reveal more without hiding the task](<controls/progressive-disclosure.md>).
- [Design motion that helps people use the interface](<animate.md>) · `animate` <a id="method-animate"></a>
  Decide what a movement communicates, what drives it, how it responds to input and how it reads with less motion.
  - Read first: [Carry meaning from the source to the rendered design](<design.md>).
  - Read as needed: [Give expressive motion a purpose](<animate/expressive-motion.md>), [Keep repeated and pending responses useful](<animate/frequency-and-pending.md>), [Keep motion responsive when its input changes](<animate/interruption-reversal.md>), [Implement motion from the shared design](<animate/motion-implementation.md>), [Choose the lightest animation mechanism](<animate/motion-toolchain.md>), [Diagnose motion in the browser](<animate/practical-tips.md>), [Give control motion a clear job](<animate/productive-motion.md>), [Design the reduced-motion alternative](<animate/reduced-motion.md>), [Show what happens first](<animate/temporal-hierarchy.md>), [Choose what advances the motion](<animate/time-models.md>), [Compose a sequence people can follow](<films.md>).
- [Edit the actual footage and sound](<editing.md>) · `editing` <a id="method-editing"></a>
  Cut, synchronize, caption, mix or adapt footage while preserving sources and checking the delivered picture and sound.
  - Read first: [Carry meaning from the source to the rendered design](<design.md>).
  - Read as needed: [Keep speech, captions and explanatory graphics aligned](<editing/caption-speech.md>), [Verify the export and its viewing placement](<editing/check-delivery.md>), [Keep the clocks when cutting or assembling footage](<editing/cut-and-remap.md>), [Make a cut that shows what changed](<editing/form-a-cut.md>), [Study a complete reference before carrying its craft into the cut](<editing/read-a-reference.md>), [Record a real interface demonstration](<editing/record-a-demo.md>), [Shape sound around what the viewer hears and sees](<editing/shape-sound.md>), [Compose a sequence people can follow](<films.md>).
- [Form and repair a design system](<system.md>) · `system` <a id="method-system"></a>
  Define shared design roles and components; find the source of a rendered defect and carry its fix to the interfaces that use it.
  - Read first: [Carry meaning from the source to the rendered design](<design.md>).
  - Read as needed: [Choose a source check or browser capture](<inspect/design-tools.md>), [Carry a design decision from brief to rendered work](<system/change.md>), [Trace a design problem to its owning source](<system/consumers.md>), [Design each presentation and check how it is reached](<system/presentations.md>), [Form roles and components from recurring meanings](<system/roles.md>), [Audit a shared design through complete states](<system/states.md>), [Resolve a token change through its build](<system/tokens.md>), [Carry a design through the web build](<web.md>).
- [Inspect an interface in its rendered context](<inspect.md>) · `inspect` <a id="method-inspect"></a>
  Inspect the actual browser interface through navigation, presentation modes, capability loss and measured captures; judge the design separately from the measurements.
  - Read first: [Make the browser task accessible](<access/web.md>).
  - Read as needed: [Design motion that helps people use the interface](<animate.md>), [Design controls that work through the whole task](<controls.md>), [Compose and check a live visual region](<figures.md>), [Review the current design independently](<independent.md>), [Show that a rendered check catches the defect](<inspect/check-failure-controls.md>), [Choose the cases that can answer a rendered question](<inspect/choose-cases.md>), [Critique the treatment against the actual brief](<inspect/critique-a-treatment.md>), [Choose a source check or browser capture](<inspect/design-tools.md>), [Use the review browser for what it can observe](<inspect/inspect-the-browser.md>), [Judge the design through its working parts](<inspect/lenses.md>), [Measure the defect and read the whole treatment](<inspect/measure-and-look.md>), [Find what a visual repair is trading away](<inspect/resolve-design-tensions.md>), [Check the page before judging its treatment](<inspect/sweep.md>), [Preserve meaning across presentations](<presentation.md>), [Recompose an interface without losing its task](<responsive.md>), [Compare expressive variants of an interface](<variations.md>).
- [Make an asset that belongs in its destination](<assets.md>) · `assets` <a id="method-assets"></a>
  Create or adapt a still, model, paged document or coordinated asset set from accepted references, preserving settled qualities and checking the actual export in place.
  - Read first: [Carry meaning from the source to the rendered design](<design.md>).
  - Read as needed: [Make and check a generated shot](<assets/check-generated-motion.md>), [Check the required asset variants where they will appear](<assets/check-the-export.md>), [Choose the treatment before making a set](<assets/choose-a-treatment.md>), [Keep an approved treatment coherent across a set](<assets/keep-a-set-coherent.md>), [Make and check a still or keyframe](<assets/make-and-check-a-still.md>), [Prepare a model for its actual renderer](<assets/prepare-a-model.md>), [Preserve what the supplied asset already gets right](<assets/preserve-a-source.md>), [Choose and diagnose a generation method](<generate.md>), [Preserve meaning across presentations](<presentation.md>).
- [Make the browser task accessible](<access/web.md>) · `access/web` <a id="method-access/web"></a>
  Implement complete browser access through forms, widget semantics, focus, dialogs, navigation and announcements.
  - Read first: [Make the task accessible](<access.md>).
  - Read as needed: [Check rendered contrast and pointer targets](<access/contrast-targets.md>), [Keep dialogs and previews operable](<access/dialogs-previews.md>), [Keep keyboard access and focus through a task](<access/keyboard-focus.md>), [Keep the task available when motion changes](<access/motion-accessibility.md>).
- [Make the task accessible](<access.md>) · `access` <a id="method-access"></a>
  Make the user task perceivable, operable and understandable across supported inputs and assistive technology, using the applicable accessibility criteria.
  - Read first: [Carry meaning from the source to the rendered design](<design.md>).
- [Make typography carry the intended meaning](<type.md>) · `type` <a id="method-type"></a>
  Choose or correct type roles, hierarchy, numbers, line breaks and font delivery for the intended surface.
  - Read first: [Make the browser task accessible](<access/web.md>).
  - Read as needed: [Read the type on the delivered surface](<type/check.md>), [Deliver the face and control fallback metrics](<type/fonts.md>), [Set type hierarchy, measure and rhythm](<type/hierarchy.md>), [Keep sense and precision when lines break](<type/line-breaks.md>), [Choose reading, display, system and figure roles](<type/roles.md>).
- [Preserve meaning across presentations](<presentation.md>) · `presentation` <a id="method-presentation"></a>
  Keep claims, roles, relationships, qualifications and stages clear when the medium changes or a feature becomes unavailable.
  - Read first: [Carry meaning from the source to the rendered design](<design.md>).
  - Read as needed: [Make the task accessible](<access.md>), [Choose the presentation from the reader’s task](<presentation/choose-a-reading-mode.md>), [Check what the reader receives in each form](<presentation/compare-forms.md>), [Keep facts and relationships through a change of form](<presentation/preserve-the-payload.md>), [Resolve each input from the source that owns it](<presentation/resolve-the-inputs.md>), [Keep the task available when information is missing](<presentation/show-an-honest-gap.md>).
- [Recognize unconsidered design choices](<art-direction/recognize-defaults.md>) · `art-direction/recognize-defaults` <a id="method-art-direction/recognize-defaults"></a>
  Recognize generic, timid or excessive design choices and distinguish them from justified use. Guard against misleading facts, states and capability claims.
  - Read first: [Choose a visual direction from the actual brief](<art-direction.md>).
- [Recompose an interface without losing its task](<responsive.md>) · `responsive` <a id="method-responsive"></a>
  Adapt an interface to changes in space, input, zoom and available capabilities while preserving its task, content and design.
  - Read first: [Make the browser task accessible](<access/web.md>).
  - Read as needed: [Keep the task when a capability is absent](<responsive/capabilities.md>), [Preserve meaning as the layout changes](<responsive/order.md>), [Find the element that causes overflow](<responsive/overflow.md>), [Design for the visible viewport and its input](<responsive/viewport.md>).
- [Review the current design independently](<independent.md>) · `independent` <a id="method-independent"></a>
  Give an independent reviewer the current brief, originals and exact artifact; obtain findings that state what the reviewer actually inspected.
  - Read first: [Carry meaning from the source to the rendered design](<design.md>).

## Tasks

- [Brand discovery](#method-brand)
- [Build or repair the requested interface](<build-interface.md>) · `build-interface` <a id="method-build-interface"></a>
  Build or repair the requested interface from its accepted direction and references. Use design-system for a proposal and browser-task for a checking task.
  - Read first: [Form and repair a design system](<system.md>), [Choose a visual direction from the actual brief](<art-direction.md>), [Inspect an interface in its rendered context](<inspect.md>), [Establish what actually ran](<../engineering/execution.md>), [Start from the creative result the task needs](<creative-work.md>).
- [Check a task in the desktop application](<desktop-task.md>) · `desktop-task` <a id="method-desktop-task"></a>
  Exercise the requested desktop task in isolated state and keep useful failure diagnostics.
  - Read first: [Check a task from entry to result](<user-task.md>), [Make the task accessible](<access.md>).
  - The task can call on the role from [Choose checks that can catch the failure](<../engineering/testing.md>).
- [Check a user task in the browser](<browser-task.md>) · `browser-task` <a id="method-browser-task"></a>
  Exercise the requested browser task in its agreed test environment, including behavior, visual state, accessibility and privacy.
  - Read first: [Build web interfaces around browser behaviour](<../engineering/web.md>), [Check a task from entry to result](<user-task.md>), [Inspect an interface in its rendered context](<inspect.md>).
  - The task can call on the role from [Choose checks that can catch the failure](<../engineering/testing.md>).
- [Check an image workflow from request to export](#method-image-workflow)
- [Find repeated design problems](<audit-design.md>) · `audit-design` <a id="method-audit-design"></a>
  Find recurring visual, token, component and accessibility problems in an existing interface.
  - Read first: [Form and repair a design system](<system.md>), [Inspect an interface in its rendered context](<inspect.md>), [Start from the creative result the task needs](<creative-work.md>).
- [Propose a shared design system](<design-system.md>) · `design-system` <a id="method-design-system"></a>
  Propose a shared design system from an existing product or accepted direction.
  - Read first: [Form and repair a design system](<system.md>), [Choose a visual direction from the actual brief](<art-direction.md>), [Make the task accessible](<access.md>), [Start from the creative result the task needs](<creative-work.md>).
  - The task can call on the role from [Design an accessible interaction](<access-review.md>).
- [Request a design critique](<request-critique.md>) · `request-critique` <a id="method-request-critique"></a>
  Request an independent design judgment of the exact plan or rendered artifact.
  - Read first: [Review the current design independently](<independent.md>).
  - The task can call on the role from [Critique the design against its intended outcome](<critic.md>).
- [Request checks of a design implementation](<request-checks.md>) · `request-checks` <a id="method-request-checks"></a>
  Request independent checks of measurable claims about the exact design implementation.
  - Read first: [Review the current design independently](<independent.md>).
  - The task can call on the role from [Verify the implementation and inspect its actual output](<verifier.md>).
- [Review the story and timing of one film](<review-film.md>) · `review-film` <a id="method-review-film"></a>
  Review the story, pacing and exact rendered cut against its delivery brief.
  - Read first: [Compose a sequence people can follow](<films.md>), [Review the current design independently](<independent.md>).
  - The task can call on the role from [Critique the design against its intended outcome](<critic.md>).
  - The task can call on the role from [Verify the implementation and inspect its actual output](<verifier.md>).

## Roles

- [Critique the design against its intended outcome](<critic.md>) · `critic` <a id="method-critic"></a>
  Judge the exact plan or rendered design against the brief and original sources.
  - Read first: [Recognize unconsidered design choices](<art-direction/recognize-defaults.md>), [Review the current design independently](<independent.md>).
  - Read as needed: [Judge the design through its working parts](<inspect/lenses.md>).
- [Design an accessible interaction](<access-review.md>) · `access-review` <a id="method-access-review"></a>
  Review whether the intended user task is accessible in the interface.
  - Read first: [Make the task accessible](<access.md>).
- [Verify the implementation and inspect its actual output](<verifier.md>) · `verifier` <a id="method-verifier"></a>
  Independently inspect the exact implementation and verify its measurable claims.
  - Read first: [Review the current design independently](<independent.md>).

## Stacks and tools

- [Apply color roles in CSS](<colour/css.md>) · `colour/css` <a id="method-colour/css"></a>
  When implementing colour roles, state derivations or light and dark pairs in a stylesheet.
  - Uses · guide (internal), stack
  - Read first: [Choose color by role, perception and delivery](<colour.md>).
  - Read as needed: [Map a colour to its destination gamut](<colour/map-gamut.md>), [Assign ramp stops and derive control states](<colour/map-ramp-stops-to-roles.md>), [Choose what material and light communicate](<surfaces.md>).
- [Apply input states and transitions in CSS](<web/states.md>) · `web/states` <a id="method-web/states"></a>
  To give a built-in control its input states, or to animate an existing disclosure without a second state machine.
  - Uses · guide (internal), stack
  - Read first: [Carry a design through the web build](<web.md>).
  - Read as needed: [Make the browser task accessible](<access/web.md>), [Reverse or retarget a control in flight](<animate/retarget-controls.md>), [Keep the task when a capability is absent](<responsive/capabilities.md>), [Design for the visible viewport and its input](<responsive/viewport.md>).
- [Build a page animation with anime.js](<animate/animejs/guide.md>) · `animate/animejs/guide` <a id="method-animate/animejs/guide"></a>
  Use it for ordered steps, lines that draw after their endpoints appear or an SVG shape that morphs, with examples for anime.js 4.5.0.
  - Uses · guide (internal), stack
  - Read first: [Design motion that helps people use the interface](<animate.md>).
  - Read as needed: [Find the anime.js 4 API for your task](<animate/animejs/api-v4.md>), [Move an anime.js 3 animation to version 4](<animate/animejs/migrate-animejs-3.md>), [Diagnose an anime.js animation](<animate/animejs/practical-tips.md>), [Sequence steps and draw SVG with anime.js](<animate/animejs/timelines-svg.md>), [Use tokens and reduced motion with anime.js](<animate/animejs/tokens-reduced-motion.md>), [Keep motion responsive when its input changes](<animate/interruption-reversal.md>), [Implement motion from the shared design](<animate/motion-implementation.md>), [Choose the lightest animation mechanism](<animate/motion-toolchain.md>), [Build a page animation with Motion](<animate/motion/guide.md>), [Pause work and resume from the same state](<animate/pause-and-resume.md>), [Design the reduced-motion alternative](<animate/reduced-motion.md>), [Show what happens first](<animate/temporal-hierarchy.md>), [Choose what advances the motion](<animate/time-models.md>), [Choose a visual direction from the actual brief](<art-direction.md>), [Compose and check a live visual region](<figures.md>), [Compose a sequence people can follow](<films.md>), [Inspect an interface in its rendered context](<inspect.md>), [Preserve meaning across presentations](<presentation.md>), [Choose what material and light communicate](<surfaces.md>), [Check a task from entry to result](<user-task.md>).
- [Build a page animation with Motion](<animate/motion/guide.md>) · `animate/motion/guide` <a id="method-animate/motion/guide"></a>
  Use it for the Motion engine's API mechanics in an island, after the design has decided what moves, why and how fast.
  - Uses · guide (internal), stack
  - Read first: [Design motion that helps people use the interface](<animate.md>).
  - Read as needed: [Build a page animation with anime.js](<animate/animejs/guide.md>), [Give expressive motion a purpose](<animate/expressive-motion.md>), [Choose feedback roles and timing](<animate/feedback-roles.md>), [Keep motion responsive when its input changes](<animate/interruption-reversal.md>), [Implement motion from the shared design](<animate/motion-implementation.md>), [Choose the lightest animation mechanism](<animate/motion-toolchain.md>), [Use the Motion JavaScript API in a component](<animate/motion/islands-api.md>), [Diagnose a Motion animation](<animate/motion/practical-tips.md>), [Convert design tokens to Motion options](<animate/motion/token-presets.md>), [Give control motion a clear job](<animate/productive-motion.md>), [Read timing and spring roles from the system](<animate/read-tokens.md>), [Design the reduced-motion alternative](<animate/reduced-motion.md>), [Reverse or retarget a control in flight](<animate/retarget-controls.md>), [Build a scroll-linked effect or one-time arrival](<animate/scroll/guide.md>), [Choose what advances the motion](<animate/time-models.md>), [Choose a visual direction from the actual brief](<art-direction.md>), [Design controls that work through the whole task](<controls.md>), [Compose and check a live visual region](<figures.md>), [Compose a sequence people can follow](<films.md>), [Inspect an interface in its rendered context](<inspect.md>), [Preserve meaning across presentations](<presentation.md>), [Choose what material and light communicate](<surfaces.md>), [Check a task from entry to result](<user-task.md>), [Carry a design through the web build](<web.md>).
- [Build a scroll-linked effect or one-time arrival](<animate/scroll/guide.md>) · `animate/scroll/guide` <a id="method-animate/scroll/guide"></a>
  Use it to implement a selected page treatment that responds to scrolling while the reader stays in control, once the brief has decided the effect.
  - Uses · guide (internal), stack
  - Read first: [Design motion that helps people use the interface](<animate.md>).
  - Read as needed: [Make the browser task accessible](<access/web.md>), [Build a page animation with anime.js](<animate/animejs/guide.md>), [Choose feedback roles and timing](<animate/feedback-roles.md>), [Choose the lightest animation mechanism](<animate/motion-toolchain.md>), [Build a page animation with Motion](<animate/motion/guide.md>), [Give control motion a clear job](<animate/productive-motion.md>), [Design the reduced-motion alternative](<animate/reduced-motion.md>), [Keep an AOS reveal accessible and usable](<animate/scroll/aos.md>), [Use browser scroll timelines and arrival observers](<animate/scroll/native-scroll.md>), [Diagnose a scroll effect or arrival](<animate/scroll/practical-tips.md>), [Show what happens first](<animate/temporal-hierarchy.md>), [Choose a visual direction from the actual brief](<art-direction.md>), [Compose and check a live visual region](<figures.md>), [Compose a sequence people can follow](<films.md>), [Inspect an interface in its rendered context](<inspect.md>), [Check a task from entry to result](<user-task.md>).
- [capture](<capture.toml>) · `capture` <a id="method-capture"></a>
  Open supplied rendered URLs in Chromium and record captures and measurements from the requested profile.
  - Uses · tool recipe
- [Check and render a local HyperFrames composition](<films/hyperframes.md>) · `films/hyperframes` <a id="method-films/hyperframes"></a>
  When the project chose HyperFrames for an authored timeline.
  - Uses · guide (internal), stack
  - Read first: [Compose a sequence people can follow](<films.md>).
- [check-source](<check-source.toml>) · `check-source` <a id="method-check-source"></a>
  Check supplied HTML, CSS and script files for source problems and report which files were scanned.
  - Uses · tool recipe
- [Deliver an authored animation with a controlled player](<figures/authored-players.md>) · `figures/authored-players` <a id="method-figures/authored-players"></a>
  When the timed artwork is the asset and the destination can deliver the format, player and dependencies.
  - Uses · guide (internal), stack
  - Read first: [Compose and check a live visual region](<figures.md>).
  - Read as needed: [Choose and budget a drawing layer](<figures/budget-a-scene.md>).
- [Prepare a Midjourney request and inspect the result](<generate/midjourney.md>) · `generate/midjourney` <a id="method-generate/midjourney"></a>
  When the project chose Midjourney and you need to prepare a request and inspect what comes back.
  - Uses · guide (internal), stack
  - Read first: [Choose and diagnose a generation method](<generate.md>).
- [Prepare and check a ControlNet map](<generate/controlnet.md>) · `generate/controlnet` <a id="method-generate/controlnet"></a>
  When the generator needs geometry or pose from a prepared control map.
  - Uses · guide (internal), stack
  - Read first: [Choose and diagnose a generation method](<generate.md>).
- [Render a floating layer with a legible fallback](<web/floating-layers.md>) · `web/floating-layers` <a id="method-web/floating-layers"></a>
  When a floating layer must show enough of what passes behind it to keep depth or context.
  - Uses · guide (internal), stack
  - Read first: [Carry a design through the web build](<web.md>).
  - Read as needed: [Test translucency and texture where content moves](<surfaces/check-the-surface.md>).
- [Run and compare a ComfyUI graph](<generate/comfyui.md>) · `generate/comfyui` <a id="method-generate/comfyui"></a>
  When the project generates with a local ComfyUI graph and needs to run it and compare results.
  - Uses · guide (internal), stack
  - Read first: [Choose and diagnose a generation method](<generate.md>).
  - Read as needed: [Prepare and check a ControlNet map](<generate/controlnet.md>), [Check a model or dataset at its intended revision](<../model-work/artifact.md>), [Inspect the Hugging Face Hub](<../model-work/hugging-face.md>), [Check the evidence for a proposed source use](<../research/source-rights.md>).
- [Run and recover a WebGL drawing region](<figures/webgl.md>) · `figures/webgl` <a id="method-figures/webgl"></a>
  Use it to start, size and recover a WebGL drawing region, from the drawing buffer and pixel ratio to losing and restoring the context.
  - Uses · guide (internal), stack
  - Read first: [Compose and check a live visual region](<figures.md>).
- [Use a view transition without losing navigation](<web/navigation.md>) · `web/navigation` <a id="method-web/navigation"></a>
  When continuity explains a real relationship, such as an item moving from a list into a detail view.
  - Uses · guide (internal), stack
  - Read first: [Carry a design through the web build](<web.md>).

## Other supporting resources

- [Animate and tween with anime.js](<animate/animejs/animate-and-tween.md>) · `animate/animejs/animate-and-tween` <a id="method-animate/animejs/animate-and-tween"></a>
  Use it to choose imports, targets and tween parameters once the movement and its clock are decided.
  - Uses · guide (internal)
  - Read first: [Design motion that helps people use the interface](<animate.md>), [Find the anime.js 4 API for your task](<animate/animejs/api-v4.md>).
  - Read as needed: [Implement motion from the shared design](<animate/motion-implementation.md>), [Read timing and spring roles from the system](<animate/read-tokens.md>), [Carry a design through the web build](<web.md>).
- [Answer a press immediately and commit the intended action](<controls/press-and-commit.md>) · `controls/press-and-commit` <a id="method-controls/press-and-commit"></a>
  When a press feels inert, a click commits too early or a repeated action has side effects.
  - Uses · guide (internal)
  - Read first: [Design controls that work through the whole task](<controls.md>).
- [Assign ramp stops and derive control states](<colour/map-ramp-stops-to-roles.md>) · `colour/map-ramp-stops-to-roles` <a id="method-colour/map-ramp-stops-to-roles"></a>
  Use it to give each ramp stop a job on a real surface and to derive control states once for the controls that share a rule.
  - Uses · guide (internal)
  - Read first: [Choose color by role, perception and delivery](<colour.md>).
  - Read as needed: [Apply color roles in CSS](<colour/css.md>).
- [Audit a shared design through complete states](<system/states.md>) · `system/states` <a id="method-system/states"></a>
  Use it to audit a shared design through representative journeys and complete states rather than attractive screenshots.
  - Uses · guide (internal)
  - Read first: [Form and repair a design system](<system.md>).
- [Build a board that leads to decisions](<art-direction/build-a-board.md>) · `art-direction/build-a-board` <a id="method-art-direction/build-a-board"></a>
  Use it when a direction is still open, to gather references across disciplines into a board that frames what needs deciding.
  - Uses · guide (internal)
  - Read first: [Choose a visual direction from the actual brief](<art-direction.md>).
- [Build a perceptual ramp before assigning roles](<colour/build-a-ramp.md>) · `colour/build-a-ramp` <a id="method-colour/build-a-ramp"></a>
  When the grounds, lines or reading ink need a coherent ladder of lightness.
  - Uses · guide (internal)
  - Read first: [Choose color by role, perception and delivery](<colour.md>).
  - Read as needed: [Measure contrast on the surface that people read](<colour/contrast-wcag.md>), [Map a colour to its destination gamut](<colour/map-gamut.md>), [Make color one cue for a meaning](<colour/meaning-and-context.md>).
- [Build the origin and reduced form into the control](<animate/preserve-transform-origin.md>) · `animate/preserve-transform-origin` <a id="method-animate/preserve-transform-origin"></a>
  Use it to build CSS transitions, the transform origin taken from the trigger and the reduced-motion form into a control.
  - Uses · guide (internal)
  - Read first: [Design motion that helps people use the interface](<animate.md>), [Implement motion from the shared design](<animate/motion-implementation.md>).
  - Read as needed: [Build a page animation with anime.js](<animate/animejs/guide.md>), [Choose feedback roles and timing](<animate/feedback-roles.md>), [Keep motion responsive when its input changes](<animate/interruption-reversal.md>), [Choose the lightest animation mechanism](<animate/motion-toolchain.md>), [Convert design tokens to Motion options](<animate/motion/token-presets.md>), [Design the reduced-motion alternative](<animate/reduced-motion.md>), [Choose what advances the motion](<animate/time-models.md>), [Carry a design through the web build](<web.md>).
- [Carry a design decision from brief to rendered work](<system/change.md>) · `system/change` <a id="method-system/change"></a>
  Use it to carry a design decision from the request to the rendered work, recording only the decisions the work reaches.
  - Uses · guide (internal)
  - Read first: [Form and repair a design system](<system.md>).
- [Carry a reference mechanism into a sequence](<films/learn-from-a-reference.md>) · `films/learn-from-a-reference` <a id="method-films/learn-from-a-reference"></a>
  Use it to learn the mechanism of a reference, its opening, action, joins and holds, and carry it into a sequence at the fidelity its role allows.
  - Uses · guide (internal)
  - Read first: [Compose a sequence people can follow](<films.md>).
- [Carry meaning from the source to the rendered design](<design.md>) · `design` <a id="method-design"></a>
  Carry source meaning through design intent, shared roles and the medium's implementation into an inspected result.
  - Uses · guide (internal)
- [Check a layout on the rendered page](<layout/check.md>) · `layout/check` <a id="method-layout/check"></a>
  Use it to inspect a layout on the rendered page with a grid overlay, computed geometry or a blurred capture, and to correct what you find.
  - Uses · guide (internal)
  - Read first: [Compose meaning in space](<layout.md>).
  - Read as needed: [Tune density and the space between things](<layout/density.md>).
- [Check rendered contrast and pointer targets](<access/contrast-targets.md>) · `access/contrast-targets` <a id="method-access/contrast-targets"></a>
  To judge real text, controls and hit regions on the surface where people use them.
  - Uses · guide (internal)
  - Read first: [Make the task accessible](<access.md>), [Make the browser task accessible](<access/web.md>).
- [Check the page before judging its treatment](<inspect/sweep.md>) · `inspect/sweep` <a id="method-inspect/sweep"></a>
  Check ordinary page failures on the rendered result
  - Uses · guide (internal)
  - Read first: [Inspect an interface in its rendered context](<inspect.md>).
  - Read as needed: [Judge the design through its working parts](<inspect/lenses.md>).
- [Check the required asset variants where they will appear](<assets/check-the-export.md>) · `assets/check-the-export` <a id="method-assets/check-the-export"></a>
  Inspect a paged document for missing meaning and hidden material. Check each required variant after resizing, encoding and integration.
  - Uses · guide (internal)
  - Read first: [Make an asset that belongs in its destination](<assets.md>).
  - Read as needed: [Preserve meaning across presentations](<presentation.md>).
- [Check what the reader receives in each form](<presentation/compare-forms.md>) · `presentation/compare-forms` <a id="method-presentation/compare-forms"></a>
  Use it to check what the reader receives in each affected form, with expected facts sourced independently of the template that renders them.
  - Uses · guide (internal)
  - Read first: [Preserve meaning across presentations](<presentation.md>).
- [Choose a color space for the operation](<colour/choose-a-space.md>) · `colour/choose-a-space` <a id="method-colour/choose-a-space"></a>
  Use it to pick the colour space for each operation, such as ramps, mixing, gamut checks and delivery.
  - Uses · guide (internal)
  - Read first: [Choose color by role, perception and delivery](<colour.md>).
  - Read as needed: [Measure contrast on the surface that people read](<colour/contrast-wcag.md>).
- [Choose a construction for the visible change](<films/choose-a-mechanism.md>) · `films/choose-a-mechanism` <a id="method-films/choose-a-mechanism"></a>
  Choose the visual construction that makes a change understandable
  - Uses · guide (internal)
  - Read first: [Compose a sequence people can follow](<films.md>).
  - Read as needed: [Stage the action and protect the reading plane](<films/design-the-shot.md>), [Plan a shot from both ends](<films/frame-a-shot.md>).
- [Choose a sequence clock and placement](<films/choose-the-clock.md>) · `films/choose-the-clock` <a id="method-films/choose-the-clock"></a>
  Use it to pick the clock and delivery surface of a sequence, a linear film or a scene mounted in a page, and to verify seeking.
  - Uses · guide (internal)
  - Read first: [Compose a sequence people can follow](<films.md>).
  - Read as needed: [Design motion that helps people use the interface](<animate.md>), [Make an asset that belongs in its destination](<assets.md>), [Edit the actual footage and sound](<editing.md>), [Compose and check a live visual region](<figures.md>).
- [Choose a source check or browser capture](<inspect/design-tools.md>) · `inspect/design-tools` <a id="method-inspect/design-tools"></a>
  Use it to choose between a source check, a browser capture and keyboard, pointer or assistive technology for the behaviour you need to see.
  - Uses · guide (internal)
  - Read first: [Inspect an interface in its rendered context](<inspect.md>).
- [Choose and budget a drawing layer](<figures/budget-a-scene.md>) · `figures/budget-a-scene` <a id="method-figures/budget-a-scene"></a>
  Use it to choose whether a drawing layer is a live renderer or a still, pose set or film, and to budget it.
  - Uses · guide (internal)
  - Read first: [Compose and check a live visual region](<figures.md>).
  - Read as needed: [Run and recover a WebGL drawing region](<figures/webgl.md>), [Choose a sequence clock and placement](<films/choose-the-clock.md>).
- [Choose feedback roles and timing](<animate/feedback-roles.md>) · `animate/feedback-roles` <a id="method-animate/feedback-roles"></a>
  Use it to give each interaction a reason to move, a response to interruption and a useful reduced form, from the project's shared timing and curve roles.
  - Uses · guide (internal)
  - Read first: [Design motion that helps people use the interface](<animate.md>), [Give control motion a clear job](<animate/productive-motion.md>).
  - Read as needed: [Give expressive motion a purpose](<animate/expressive-motion.md>), [Build the origin and reduced form into the control](<animate/preserve-transform-origin.md>), [Design the reduced-motion alternative](<animate/reduced-motion.md>), [Design controls that work through the whole task](<controls.md>).
- [Choose reading, display, system and figure roles](<type/roles.md>) · `type/roles` <a id="method-type/roles"></a>
  Use it to assign reading, display, system and figure roles before choosing faces.
  - Uses · guide (internal)
  - Read first: [Make typography carry the intended meaning](<type.md>).
- [Choose the cases that can answer a rendered question](<inspect/choose-cases.md>) · `inspect/choose-cases` <a id="method-inspect/choose-cases"></a>
  Use it to choose the builds, routes, tasks and conditions that can answer a rendered question, including every previously failing case.
  - Uses · guide (internal)
  - Read first: [Inspect an interface in its rendered context](<inspect.md>).
- [Choose the lightest animation mechanism](<animate/motion-toolchain.md>) · `animate/motion-toolchain` <a id="method-animate/motion-toolchain"></a>
  Use it to decide between CSS, a browser API and a library for the change you designed.
  - Uses · guide (internal)
  - Read first: [Design motion that helps people use the interface](<animate.md>).
  - Read as needed: [Build a page animation with anime.js](<animate/animejs/guide.md>), [Choose feedback roles and timing](<animate/feedback-roles.md>), [Keep repeated and pending responses useful](<animate/frequency-and-pending.md>), [Keep motion responsive when its input changes](<animate/interruption-reversal.md>), [Implement motion from the shared design](<animate/motion-implementation.md>), [Build a page animation with Motion](<animate/motion/guide.md>), [Build the origin and reduced form into the control](<animate/preserve-transform-origin.md>), [Give control motion a clear job](<animate/productive-motion.md>), [Design the reduced-motion alternative](<animate/reduced-motion.md>), [Reverse or retarget a control in flight](<animate/retarget-controls.md>), [Keep an AOS reveal accessible and usable](<animate/scroll/aos.md>), [Build a scroll-linked effect or one-time arrival](<animate/scroll/guide.md>), [Choose what advances the motion](<animate/time-models.md>), [Choose a visual direction from the actual brief](<art-direction.md>), [Compose and check a live visual region](<figures.md>), [Compose a sequence people can follow](<films.md>), [Inspect an interface in its rendered context](<inspect.md>), [Carry a design through the web build](<web.md>).
- [Choose the presentation from the reader’s task](<presentation/choose-a-reading-mode.md>) · `presentation/choose-a-reading-mode` <a id="method-presentation/choose-a-reading-mode"></a>
  Use it to choose reading density, grouping and visible tools from what most readers came to do.
  - Uses · guide (internal)
  - Read first: [Preserve meaning across presentations](<presentation.md>).
  - Read as needed: [Keep facts and relationships through a change of form](<presentation/preserve-the-payload.md>).
- [Choose the relation between a live region and its page](<figures/compose-layers.md>) · `figures/compose-layers` <a id="method-figures/compose-layers"></a>
  Use it to decide what a live region contributes to its page, atmosphere, explanation, pacing, orientation or interaction, before choosing a library.
  - Uses · guide (internal)
  - Read first: [Compose and check a live visual region](<figures.md>).
- [Choose the treatment before making a set](<assets/choose-a-treatment.md>) · `assets/choose-a-treatment` <a id="method-assets/choose-a-treatment"></a>
  Use it before making a set of assets, to separate what the set shares from what each shot may vary and to settle the image before multiplying it.
  - Uses · guide (internal)
  - Read first: [Make an asset that belongs in its destination](<assets.md>).
- [Choose what advances the motion](<animate/time-models.md>) · `animate/time-models` <a id="method-animate/time-models"></a>
  Use it to choose, for each moving part, what advances it before choosing a tool.
  - Uses · guide (internal)
  - Read first: [Design motion that helps people use the interface](<animate.md>), [Keep motion responsive when its input changes](<animate/interruption-reversal.md>).
  - Read as needed: [Make the browser task accessible](<access/web.md>), [Pause work and resume from the same state](<animate/pause-and-resume.md>), [Choose a visual direction from the actual brief](<art-direction.md>), [Compose a sequence people can follow](<films.md>).
- [Choose what to hold while generating an edit](<generate/choose-what-to-hold.md>) · `generate/choose-what-to-hold` <a id="method-generate/choose-what-to-hold"></a>
  Use it to match a control to each detail that must stay the same while generating an edit, and the comparison that shows whether it held.
  - Uses · guide (internal)
  - Read first: [Choose and diagnose a generation method](<generate.md>).
- [Choose where search and commands belong](<controls/command-entry.md>) · `controls/command-entry` <a id="method-controls/command-entry"></a>
  When choosing a search entry, shortcut, shared dialog, persistent panel or result page.
  - Uses · guide (internal)
  - Read first: [Design controls that work through the whole task](<controls.md>).
- [Combine structural controls without freezing the subject](<generate/combine-controls.md>) · `generate/combine-controls` <a id="method-generate/combine-controls"></a>
  Use it to choose structural maps such as edges, depth and pose for the structure they carry without freezing the subject.
  - Uses · guide (internal)
  - Read first: [Choose and diagnose a generation method](<generate.md>).
- [Compare a generation hypothesis](<generate/plan-a-round.md>) · `generate/plan-a-round` <a id="method-generate/plan-a-round"></a>
  Use it to choose the next generation action from the observed defect, comparing one hypothesis instead of rerolling.
  - Uses · guide (internal)
  - Read first: [Choose and diagnose a generation method](<generate.md>).
- [Compare color relationships on the page](<colour/compare-by-role.md>) · `colour/compare-by-role` <a id="method-colour/compare-by-role"></a>
  When a harmony formula, emotion label or swatch sheet is choosing the palette before you have seen it in use.
  - Uses · guide (internal)
  - Read first: [Choose color by role, perception and delivery](<colour.md>).
- [Compare identities across the same design system](<art-direction/compare-identities.md>) · `art-direction/compare-identities` <a id="method-art-direction/compare-identities"></a>
  When related products, publications or brands need a recognisable identity of their own while sharing interface behaviour.
  - Uses · guide (internal)
  - Read first: [Choose a visual direction from the actual brief](<art-direction.md>).
- [Control anime.js playback and scopes](<animate/animejs/playback-and-scopes.md>) · `animate/animejs/playback-and-scopes` <a id="method-animate/animejs/playback-and-scopes"></a>
  Use it to change a running animation, wire scrolling to it or clean up a scope.
  - Uses · guide (internal)
  - Read first: [Design motion that helps people use the interface](<animate.md>), [Find the anime.js 4 API for your task](<animate/animejs/api-v4.md>).
  - Read as needed: [Use tokens and reduced motion with anime.js](<animate/animejs/tokens-reduced-motion.md>), [Choose feedback roles and timing](<animate/feedback-roles.md>), [Give control motion a clear job](<animate/productive-motion.md>), [Reverse or retarget a control in flight](<animate/retarget-controls.md>), [Build a scroll-linked effect or one-time arrival](<animate/scroll/guide.md>), [Compose a sequence people can follow](<films.md>), [Inspect an interface in its rendered context](<inspect.md>).
- [Convert design tokens to Motion options](<animate/motion/token-presets.md>) · `animate/motion/token-presets` <a id="method-animate/motion/token-presets"></a>
  Use it to turn shared motion tokens into the options of a Motion call in an island.
  - Uses · guide (internal)
  - Read first: [Design motion that helps people use the interface](<animate.md>), [Build a page animation with Motion](<animate/motion/guide.md>).
  - Read as needed: [Make the browser task accessible](<access/web.md>), [Build a page animation with anime.js](<animate/animejs/guide.md>), [Choose feedback roles and timing](<animate/feedback-roles.md>), [Implement motion from the shared design](<animate/motion-implementation.md>), [Give control motion a clear job](<animate/productive-motion.md>), [Read timing and spring roles from the system](<animate/read-tokens.md>), [Design the reduced-motion alternative](<animate/reduced-motion.md>), [Show what happens first](<animate/temporal-hierarchy.md>), [Choose a visual direction from the actual brief](<art-direction.md>), [Choose what material and light communicate](<surfaces.md>), [Carry a design through the web build](<web.md>).
- [Critique the treatment against the actual brief](<inspect/critique-a-treatment.md>) · `inspect/critique-a-treatment` <a id="method-inspect/critique-a-treatment"></a>
  Use it to read the whole rendered page at its ordinary size and judge what registers first against the actual brief.
  - Uses · guide (internal)
  - Read first: [Inspect an interface in its rendered context](<inspect.md>).
  - Read as needed: [Judge the design through its working parts](<inspect/lenses.md>).
- [Cut between shots for a reason](<films/relate-shots.md>) · `films/relate-shots` <a id="method-films/relate-shots"></a>
  Use it to choose what the incoming shot says about the outgoing one, with a vocabulary of joins to test involved transitions.
  - Uses · guide (internal)
  - Read first: [Compose a sequence people can follow](<films.md>).
  - Read as needed: [Design motion that helps people use the interface](<animate.md>).
- [Decide what a sequence helps the viewer understand](<films/choose-a-sequence.md>) · `films/choose-a-sequence` <a id="method-films/choose-a-sequence"></a>
  Use it to decide whether change across time is what the viewer should see, and to map each beat to something visible.
  - Uses · guide (internal)
  - Read first: [Compose a sequence people can follow](<films.md>).
- [Deliver the face and control fallback metrics](<type/fonts.md>) · `type/fonts` <a id="method-type/fonts"></a>
  Use it to deliver the designed face with its rights, glyphs and features, and to control the metrics of its fallback.
  - Uses · guide (internal)
  - Read first: [Make typography carry the intended meaning](<type.md>).
  - Read as needed: [Set type hierarchy, measure and rhythm](<type/hierarchy.md>).
- [Design each presentation and check how it is reached](<system/presentations.md>) · `system/presentations` <a id="method-system/presentations"></a>
  Use it to design the light, dark and reduced renditions as usable states and to check each route the project offers to reach them.
  - Uses · guide (internal)
  - Read first: [Form and repair a design system](<system.md>).
  - Read as needed: [Recompose an interface without losing its task](<responsive.md>), [Keep the task when a capability is absent](<responsive/capabilities.md>).
- [Design for the visible viewport and its input](<responsive/viewport.md>) · `responsive/viewport` <a id="method-responsive/viewport"></a>
  Use it to design for the viewport people actually have, including changing browser chrome, safe-area insets, zoom and text resizing.
  - Uses · guide (internal)
  - Read first: [Recompose an interface without losing its task](<responsive.md>).
  - Read as needed: [Find the element that causes overflow](<responsive/overflow.md>).
- [Design the reduced-motion alternative](<animate/reduced-motion.md>) · `animate/reduced-motion` <a id="method-animate/reduced-motion"></a>
  Use it to design the reduced state beside the full one, removing unwanted travel while state, order and emphasis stay clear.
  - Uses · guide (internal)
  - Read first: [Design motion that helps people use the interface](<animate.md>).
  - Read as needed: [Make the browser task accessible](<access/web.md>), [Choose feedback roles and timing](<animate/feedback-roles.md>), [Implement motion from the shared design](<animate/motion-implementation.md>), [Build the origin and reduced form into the control](<animate/preserve-transform-origin.md>), [Give control motion a clear job](<animate/productive-motion.md>), [Choose a visual direction from the actual brief](<art-direction.md>), [Compose a sequence people can follow](<films.md>), [Choose what material and light communicate](<surfaces.md>).
- [Design the same roles for a dark room](<colour/design-a-dark-palette.md>) · `colour/design-a-dark-palette` <a id="method-colour/design-a-dark-palette"></a>
  Use it to design the same colour roles for a dark room, choosing the ground, reading ink and key light together.
  - Uses · guide (internal)
  - Read first: [Choose color by role, perception and delivery](<colour.md>).
  - Read as needed: [Make an asset that belongs in its destination](<assets.md>), [Choose what material and light communicate](<surfaces.md>).
- [Diagnose a Motion animation](<animate/motion/practical-tips.md>) · `animate/motion/practical-tips` <a id="method-animate/motion/practical-tips"></a>
  Use it when a Motion call in an island misbehaves, to find the check and the reference for the fault.
  - Uses · guide (internal)
  - Read first: [Design motion that helps people use the interface](<animate.md>), [Build a page animation with Motion](<animate/motion/guide.md>).
  - Read as needed: [Keep motion responsive when its input changes](<animate/interruption-reversal.md>), [Implement motion from the shared design](<animate/motion-implementation.md>), [Choose the lightest animation mechanism](<animate/motion-toolchain.md>), [Use the Motion JavaScript API in a component](<animate/motion/islands-api.md>), [Convert design tokens to Motion options](<animate/motion/token-presets.md>), [Pause work and resume from the same state](<animate/pause-and-resume.md>), [Read timing and spring roles from the system](<animate/read-tokens.md>), [Reverse or retarget a control in flight](<animate/retarget-controls.md>), [Build a scroll-linked effect or one-time arrival](<animate/scroll/guide.md>), [Use browser scroll timelines and arrival observers](<animate/scroll/native-scroll.md>), [Design controls that work through the whole task](<controls.md>), [Inspect an interface in its rendered context](<inspect.md>), [Carry a design through the web build](<web.md>).
- [Diagnose a palette in the running interface](<colour/check-the-rendered-palette.md>) · `colour/check-the-rendered-palette` <a id="method-colour/check-the-rendered-palette"></a>
  Use it when a palette misbehaves in the running interface, to pick the check that explains what you see and the change to make.
  - Uses · guide (internal)
  - Read first: [Choose color by role, perception and delivery](<colour.md>).
- [Diagnose a scroll effect or arrival](<animate/scroll/practical-tips.md>) · `animate/scroll/practical-tips` <a id="method-animate/scroll/practical-tips"></a>
  Use it to gate, write and verify anything that moves as the reader scrolls, with a check for each fault.
  - Uses · guide (internal)
  - Read first: [Design motion that helps people use the interface](<animate.md>), [Build a scroll-linked effect or one-time arrival](<animate/scroll/guide.md>).
  - Read as needed: [Make the browser task accessible](<access/web.md>), [Choose the lightest animation mechanism](<animate/motion-toolchain.md>), [Keep an AOS reveal accessible and usable](<animate/scroll/aos.md>), [Use browser scroll timelines and arrival observers](<animate/scroll/native-scroll.md>), [Choose a visual direction from the actual brief](<art-direction.md>), [Inspect an interface in its rendered context](<inspect.md>), [Recompose an interface without losing its task](<responsive.md>), [Carry a design through the web build](<web.md>).
- [Diagnose an anime.js animation](<animate/animejs/practical-tips.md>) · `animate/animejs/practical-tips` <a id="method-animate/animejs/practical-tips"></a>
  Use it when an island that draws or sequences with anime.js 4 misbehaves, to find the check and the reference for the fault.
  - Uses · guide (internal)
  - Read first: [Design motion that helps people use the interface](<animate.md>), [Build a page animation with anime.js](<animate/animejs/guide.md>).
  - Read as needed: [Find the anime.js 4 API for your task](<animate/animejs/api-v4.md>), [Control anime.js playback and scopes](<animate/animejs/playback-and-scopes.md>), [Sequence steps and draw SVG with anime.js](<animate/animejs/timelines-svg.md>), [Use tokens and reduced motion with anime.js](<animate/animejs/tokens-reduced-motion.md>), [Keep motion responsive when its input changes](<animate/interruption-reversal.md>), [Implement motion from the shared design](<animate/motion-implementation.md>), [Pause work and resume from the same state](<animate/pause-and-resume.md>), [Read timing and spring roles from the system](<animate/read-tokens.md>), [Reverse or retarget a control in flight](<animate/retarget-controls.md>), [Show what happens first](<animate/temporal-hierarchy.md>), [Compose and check a live visual region](<figures.md>), [Inspect an interface in its rendered context](<inspect.md>), [Carry a design through the web build](<web.md>).
- [Diagnose motion in the browser](<animate/practical-tips.md>) · `animate/practical-tips` <a id="method-animate/practical-tips"></a>
  Use it when a motion fault shows in the browser, to find a change to try and a way to check it.
  - Uses · guide (internal)
  - Read first: [Design motion that helps people use the interface](<animate.md>).
  - Read as needed: [Make the browser task accessible](<access/web.md>), [Give expressive motion a purpose](<animate/expressive-motion.md>), [Choose feedback roles and timing](<animate/feedback-roles.md>), [Keep repeated and pending responses useful](<animate/frequency-and-pending.md>), [Keep motion responsive when its input changes](<animate/interruption-reversal.md>), [Implement motion from the shared design](<animate/motion-implementation.md>), [Build the origin and reduced form into the control](<animate/preserve-transform-origin.md>), [Give control motion a clear job](<animate/productive-motion.md>), [Design the reduced-motion alternative](<animate/reduced-motion.md>), [Reverse or retarget a control in flight](<animate/retarget-controls.md>), [Show what happens first](<animate/temporal-hierarchy.md>), [Design controls that work through the whole task](<controls.md>), [Inspect an interface in its rendered context](<inspect.md>), [Choose what material and light communicate](<surfaces.md>), [Check a task from entry to result](<user-task.md>), [Carry a design through the web build](<web.md>).
- [Edit a reader-driven sequence](<films/scrub-by-position.md>) · `films/scrub-by-position` <a id="method-films/scrub-by-position"></a>
  Use it to edit a sequence the reader drives by scrolling, so each position reached from above or below shows the same settled picture.
  - Uses · guide (internal)
  - Read first: [Compose a sequence people can follow](<films.md>).
  - Read as needed: [Choose a sequence clock and placement](<films/choose-the-clock.md>).
- [Exercise a figure in the page that uses it](<figures/check-a-field.md>) · `figures/check-a-field` <a id="method-figures/check-a-field"></a>
  Use it to exercise a figure in the page that uses it, with its inputs, preference changes and fallbacks.
  - Uses · guide (internal)
  - Read first: [Compose and check a live visual region](<figures.md>).
  - Read as needed: [Keep the task available when motion changes](<access/motion-accessibility.md>), [Keep a meaningful still and map input to the live region](<figures/map-input.md>).
- [Exercise a real journey through failure and return](<controls/check-a-journey.md>) · `controls/check-a-journey` <a id="method-controls/check-a-journey"></a>
  After a component change that affects navigation, data, drafts or the result of an action.
  - Uses · guide (internal)
  - Read first: [Design controls that work through the whole task](<controls.md>).
- [Explain what a search result can do](<controls/command-results.md>) · `controls/command-results` <a id="method-controls/command-results"></a>
  When search needs grouping, a no-match state or an honest unavailable response.
  - Uses · guide (internal)
  - Read first: [Design controls that work through the whole task](<controls.md>).
- [Find the anime.js 4 API for your task](<animate/animejs/api-v4.md>) · `animate/animejs/api-v4` <a id="method-animate/animejs/api-v4"></a>
  Use it after choosing the movement and its clock, to find the calls for the animation, its playback or a migration.
  - Uses · guide (internal)
  - Read first: [Design motion that helps people use the interface](<animate.md>), [Build a page animation with anime.js](<animate/animejs/guide.md>).
  - Read as needed: [Animate and tween with anime.js](<animate/animejs/animate-and-tween.md>), [Move an anime.js 3 animation to version 4](<animate/animejs/migrate-animejs-3.md>), [Control anime.js playback and scopes](<animate/animejs/playback-and-scopes.md>), [Use tokens and reduced motion with anime.js](<animate/animejs/tokens-reduced-motion.md>), [Keep motion responsive when its input changes](<animate/interruption-reversal.md>), [Implement motion from the shared design](<animate/motion-implementation.md>), [Give control motion a clear job](<animate/productive-motion.md>), [Build a scroll-linked effect or one-time arrival](<animate/scroll/guide.md>), [Compose a sequence people can follow](<films.md>), [Inspect an interface in its rendered context](<inspect.md>), [Carry a design through the web build](<web.md>).
- [Find the element that causes overflow](<responsive/overflow.md>) · `responsive/overflow` <a id="method-responsive/overflow"></a>
  Use it to find the element that causes overflow by comparing scroll and client extents and inspecting real text at scale.
  - Uses · guide (internal)
  - Read first: [Recompose an interface without losing its task](<responsive.md>).
- [Find the source that should own a web change](<web/change.md>) · `web/change` <a id="method-web/change"></a>
  Use it to find the producer, contract or boundary that should own a web change before editing.
  - Uses · guide (internal)
  - Read first: [Carry a design through the web build](<web.md>).
- [Find what a visual repair is trading away](<inspect/resolve-design-tensions.md>) · `inspect/resolve-design-tensions` <a id="method-inspect/resolve-design-tensions"></a>
  Use it to find what a visual repair trades away and to recheck the other side after the change.
  - Uses · guide (internal)
  - Read first: [Inspect an interface in its rendered context](<inspect.md>).
- [Form roles and components from recurring meanings](<system/roles.md>) · `system/roles` <a id="method-system/roles"></a>
  Use it to form roles and components from recurring meanings, defining purposes before values and promoting a component only when its contract recurs.
  - Uses · guide (internal)
  - Read first: [Form and repair a design system](<system.md>).
- [Frame the design problem before choosing a form](<art-direction/frame-the-brief.md>) · `art-direction/frame-the-brief` <a id="method-art-direction/frame-the-brief"></a>
  Use it at the start of a design, to name the user, task, promise, constraints and existing evidence before choosing a form.
  - Uses · guide (internal)
  - Read first: [Choose a visual direction from the actual brief](<art-direction.md>).
- [Give an identity a subject and a working form](<art-direction/derive-an-identity.md>) · `art-direction/derive-an-identity` <a id="method-art-direction/derive-an-identity"></a>
  Use it when the brief leaves an identity open, to find a physical or spatial idea in the subject and compare different ideas on the same content.
  - Uses · guide (internal)
  - Read first: [Choose a visual direction from the actual brief](<art-direction.md>).
  - Read as needed: [Compare identities across the same design system](<art-direction/compare-identities.md>), [Set the expressive range and pace of a page](<art-direction/expressive-scale.md>).
- [Give control motion a clear job](<animate/productive-motion.md>) · `animate/productive-motion` <a id="method-animate/productive-motion"></a>
  Use it to choose a role for control motion from what the action communicates, so feedback is prompt and the interface stays usable while the drawing catches up.
  - Uses · guide (internal)
  - Read first: [Design motion that helps people use the interface](<animate.md>).
  - Read as needed: [Give expressive motion a purpose](<animate/expressive-motion.md>), [Choose feedback roles and timing](<animate/feedback-roles.md>), [Keep repeated and pending responses useful](<animate/frequency-and-pending.md>), [Implement motion from the shared design](<animate/motion-implementation.md>), [Design the reduced-motion alternative](<animate/reduced-motion.md>), [Choose a visual direction from the actual brief](<art-direction.md>), [Design controls that work through the whole task](<controls.md>), [Choose what material and light communicate](<surfaces.md>), [Carry a design through the web build](<web.md>).
- [Give expressive motion a purpose](<animate/expressive-motion.md>) · `animate/expressive-motion` <a id="method-animate/expressive-motion"></a>
  Use it when motion should draw attention to a relationship, give a material character or set a rhythm, while ordinary controls stay easy to use.
  - Uses · guide (internal)
  - Read first: [Design motion that helps people use the interface](<animate.md>).
  - Read as needed: [Keep motion responsive when its input changes](<animate/interruption-reversal.md>), [Implement motion from the shared design](<animate/motion-implementation.md>), [Give control motion a clear job](<animate/productive-motion.md>), [Show what happens first](<animate/temporal-hierarchy.md>), [Choose what advances the motion](<animate/time-models.md>), [Choose a visual direction from the actual brief](<art-direction.md>), [Compose and check a live visual region](<figures.md>), [Compose a sequence people can follow](<films.md>), [Inspect an interface in its rendered context](<inspect.md>), [Choose what material and light communicate](<surfaces.md>).
- [Give surfaces a material and depth relationship](<surfaces/choose-a-surface.md>) · `surfaces/choose-a-surface` <a id="method-surfaces/choose-a-surface"></a>
  Use it to give each surface a material and depth job and to relate highlights, shadows and edges coherently.
  - Uses · guide (internal)
  - Read first: [Choose what material and light communicate](<surfaces.md>).
- [Help people choose without unnecessary effort](<controls/attention-and-choice.md>) · `controls/attention-and-choice` <a id="method-controls/attention-and-choice"></a>
  Use it to cut the effort of choosing, by removing simultaneous unrelated decisions and ambiguous signals before removing useful content.
  - Uses · guide (internal)
  - Read first: [Design controls that work through the whole task](<controls.md>).
- [Help someone recover from a form or service failure](<controls/empty-and-error-states.md>) · `controls/empty-and-error-states` <a id="method-controls/empty-and-error-states"></a>
  Use it when a form or service fails, to show what happened, what the person can still use and the next action.
  - Uses · guide (internal)
  - Read first: [Design controls that work through the whole task](<controls.md>).
- [Implement motion from the shared design](<animate/motion-implementation.md>) · `animate/motion-implementation` <a id="method-animate/motion-implementation"></a>
  Use it to read the motion tokens, choose the CSS properties or mechanism, and profile the running interface.
  - Uses · guide (internal)
  - Read first: [Design motion that helps people use the interface](<animate.md>).
  - Read as needed: [Build a page animation with anime.js](<animate/animejs/guide.md>), [Keep motion responsive when its input changes](<animate/interruption-reversal.md>), [Choose the lightest animation mechanism](<animate/motion-toolchain.md>), [Build a page animation with Motion](<animate/motion/guide.md>), [Convert design tokens to Motion options](<animate/motion/token-presets.md>), [Build the origin and reduced form into the control](<animate/preserve-transform-origin.md>), [Give control motion a clear job](<animate/productive-motion.md>), [Profile and repair motion in the browser](<animate/profile-a-frame.md>), [Read timing and spring roles from the system](<animate/read-tokens.md>), [Design the reduced-motion alternative](<animate/reduced-motion.md>), [Choose what advances the motion](<animate/time-models.md>), [Compose and check a live visual region](<figures.md>), [Choose what material and light communicate](<surfaces.md>), [Carry a design through the web build](<web.md>).
- [Judge the design through its working parts](<inspect/lenses.md>) · `inspect/lenses` <a id="method-inspect/lenses"></a>
  Judge the whole treatment through its design decisions
  - Uses · guide (internal)
  - Read first: [Inspect an interface in its rendered context](<inspect.md>).
  - Read as needed: [Design motion that helps people use the interface](<animate.md>), [Choose a visual direction from the actual brief](<art-direction.md>), [Make an asset that belongs in its destination](<assets.md>), [Choose color by role, perception and delivery](<colour.md>), [Design controls that work through the whole task](<controls.md>), [Compose and check a live visual region](<figures.md>), [Choose and budget a drawing layer](<figures/budget-a-scene.md>), [Compose a sequence people can follow](<films.md>), [Compose meaning in space](<layout.md>), [Preserve meaning across presentations](<presentation.md>), [Recompose an interface without losing its task](<responsive.md>), [Choose what material and light communicate](<surfaces.md>), [Form and repair a design system](<system.md>), [Make typography carry the intended meaning](<type.md>), [Compare expressive variants of an interface](<variations.md>), [Carry a design through the web build](<web.md>).
- [Judge the whole treatment at delivery scale](<art-direction/inspect-direction.md>) · `art-direction/inspect-direction` <a id="method-art-direction/inspect-direction"></a>
  Use it to inspect the changed or representative states at delivery scale and judge the whole treatment against the direction.
  - Uses · guide (internal)
  - Read first: [Choose a visual direction from the actual brief](<art-direction.md>).
  - Read as needed: [Recognize unconsidered design choices](<art-direction/recognize-defaults.md>).
- [Keep a control understandable in every state](<controls/control-states.md>) · `controls/control-states` <a id="method-controls/control-states"></a>
  When drawing or repairing a button, link, field, disclosure or choice.
  - Uses · guide (internal)
  - Read first: [Design controls that work through the whole task](<controls.md>).
  - Read as needed: [Give control motion a clear job](<animate/productive-motion.md>), [Answer a press immediately and commit the intended action](<controls/press-and-commit.md>).
- [Keep a meaningful still and map input to the live region](<figures/map-input.md>) · `figures/map-input` <a id="method-figures/map-input"></a>
  Use it to design the still and unavailable-capability result of a live region, reserve its footprint and map input to its response.
  - Uses · guide (internal)
  - Read first: [Compose and check a live visual region](<figures.md>).
  - Read as needed: [Reverse or retarget a control in flight](<animate/retarget-controls.md>).
- [Keep an AOS reveal accessible and usable](<animate/scroll/aos.md>) · `animate/scroll/aos` <a id="method-animate/scroll/aos"></a>
  Use it to decide whether to keep AOS, how its versions differ and how to fix its failure modes.
  - Uses · guide (internal)
  - Read first: [Design motion that helps people use the interface](<animate.md>), [Build a scroll-linked effect or one-time arrival](<animate/scroll/guide.md>).
  - Read as needed: [Make the browser task accessible](<access/web.md>), [Give expressive motion a purpose](<animate/expressive-motion.md>), [Use browser scroll timelines and arrival observers](<animate/scroll/native-scroll.md>), [Inspect an interface in its rendered context](<inspect.md>).
- [Keep an approved treatment coherent across a set](<assets/keep-a-set-coherent.md>) · `assets/keep-a-set-coherent` <a id="method-assets/keep-a-set-coherent"></a>
  When several assets must read as one treatment.
  - Uses · guide (internal)
  - Read first: [Make an asset that belongs in its destination](<assets.md>).
- [Keep data, models and decoration legible](<figures/drive-a-field-with-data.md>) · `figures/drive-a-field-with-data` <a id="method-figures/drive-a-field-with-data"></a>
  Use it when a visual region shows data, a model or decoration, to bind it to the real source and state and keep invented quantities out.
  - Uses · guide (internal)
  - Read first: [Compose and check a live visual region](<figures.md>).
- [Keep dialogs and previews operable](<access/dialogs-previews.md>) · `access/dialogs-previews` <a id="method-access/dialogs-previews"></a>
  Use it when a dialog, popover or preview opens over the page, to check the modal shell, focus, reading position and drafts when it closes.
  - Uses · guide (internal)
  - Read first: [Make the task accessible](<access.md>), [Make the browser task accessible](<access/web.md>).
- [Keep facts and relationships through a change of form](<presentation/preserve-the-payload.md>) · `presentation/preserve-the-payload` <a id="method-presentation/preserve-the-payload"></a>
  Use it when a fact appears in a new form, to keep its identity, values, units, qualifications, source and the distinct roles around it.
  - Uses · guide (internal)
  - Read first: [Preserve meaning across presentations](<presentation.md>).
- [Keep focus and input working in search](<controls/command-focus.md>) · `controls/command-focus` <a id="method-controls/command-focus"></a>
  When opening, navigating or closing search, a command dialog or a result popup.
  - Uses · guide (internal)
  - Read first: [Design controls that work through the whole task](<controls.md>).
- [Keep keyboard access and focus through a task](<access/keyboard-focus.md>) · `access/keyboard-focus` <a id="method-access/keyboard-focus"></a>
  Use it to check links and buttons, the skip link, tab order and where focus goes after opening, validation, removal and close.
  - Uses · guide (internal)
  - Read first: [Make the task accessible](<access.md>), [Make the browser task accessible](<access/web.md>).
- [Keep light and state when the effect changes](<surfaces/without-travel.md>) · `surfaces/without-travel` <a id="method-surfaces/without-travel"></a>
  Use it to keep a surface's depth, state and access to its controls under reduced transparency, unsupported filters and forced colours.
  - Uses · guide (internal)
  - Read first: [Choose what material and light communicate](<surfaces.md>).
- [Keep motion responsive when its input changes](<animate/interruption-reversal.md>) · `animate/interruption-reversal` <a id="method-animate/interruption-reversal"></a>
  Use it to decide what advances each moving part and how it handles a new input, an offscreen part or a pause.
  - Uses · guide (internal)
  - Read first: [Design motion that helps people use the interface](<animate.md>).
  - Read as needed: [Make the browser task accessible](<access/web.md>), [Implement motion from the shared design](<animate/motion-implementation.md>), [Pause work and resume from the same state](<animate/pause-and-resume.md>), [Reverse or retarget a control in flight](<animate/retarget-controls.md>), [Choose what advances the motion](<animate/time-models.md>), [Choose a visual direction from the actual brief](<art-direction.md>), [Compose a sequence people can follow](<films.md>), [Choose what material and light communicate](<surfaces.md>).
- [Keep repeated and pending responses useful](<animate/frequency-and-pending.md>) · `animate/frequency-and-pending` <a id="method-animate/frequency-and-pending"></a>
  Use it to set how much an action moves by how often it happens, and to keep pending responses useful.
  - Uses · guide (internal)
  - Read first: [Design motion that helps people use the interface](<animate.md>), [Give control motion a clear job](<animate/productive-motion.md>).
  - Read as needed: [Choose a visual direction from the actual brief](<art-direction.md>), [Choose what material and light communicate](<surfaces.md>), [Carry a design through the web build](<web.md>).
- [Keep sense and precision when lines break](<type/line-breaks.md>) · `type/line-breaks` <a id="method-type/line-breaks"></a>
  Use it to break lines by sense against the longest admitted titles and real labels, and to keep text accurate when copied.
  - Uses · guide (internal)
  - Read first: [Make typography carry the intended meaning](<type.md>).
- [Keep speech, captions and explanatory graphics aligned](<editing/caption-speech.md>) · `editing/caption-speech` <a id="method-editing/caption-speech"></a>
  Use it to transcribe speech, check captions against the audio and keep captions and explanatory graphics in agreement.
  - Uses · guide (internal)
  - Read first: [Edit the actual footage and sound](<editing.md>).
- [Keep the clocks when cutting or assembling footage](<editing/cut-and-remap.md>) · `editing/cut-and-remap` <a id="method-editing/cut-and-remap"></a>
  Use it when cutting or assembling footage, to probe the inputs' dimensions, frame rate and timebase and to keep their clocks.
  - Uses · guide (internal)
  - Read first: [Edit the actual footage and sound](<editing.md>).
- [Keep the task available when information is missing](<presentation/show-an-honest-gap.md>) · `presentation/show-an-honest-gap` <a id="method-presentation/show-an-honest-gap"></a>
  Use it when information is missing, to show unknown, absent, zero, unavailable and withheld as the different states they are while the task stays available.
  - Uses · guide (internal)
  - Read first: [Preserve meaning across presentations](<presentation.md>).
- [Keep the task available when motion changes](<access/motion-accessibility.md>) · `access/motion-accessibility` <a id="method-access/motion-accessibility"></a>
  Use it when a product offers system or explicit motion preferences, to check each route, its precedence, first paint and navigation, and honest persistence.
  - Uses · guide (internal)
  - Read first: [Make the task accessible](<access.md>), [Make the browser task accessible](<access/web.md>).
  - Read as needed: [Design motion that helps people use the interface](<animate.md>).
- [Keep the task when a capability is absent](<responsive/capabilities.md>) · `responsive/capabilities` <a id="method-responsive/capabilities"></a>
  Use it to remove scripts, graphics or hover in the actual environment and check that the task survives.
  - Uses · guide (internal)
  - Read first: [Recompose an interface without losing its task](<responsive.md>).
  - Read as needed: [Design each presentation and check how it is reached](<system/presentations.md>).
- [Load the dependencies and assets the page uses](<web/dependencies.md>) · `web/dependencies` <a id="method-web/dependencies"></a>
  Use it to trace which sources, exports, routes and modules the build actually ships and loads.
  - Uses · guide (internal)
  - Read first: [Carry a design through the web build](<web.md>).
  - Read as needed: [Use a view transition without losing navigation](<web/navigation.md>).
- [Make a cut that shows what changed](<editing/form-a-cut.md>) · `editing/form-a-cut` <a id="method-editing/form-a-cut"></a>
  Use it to plan a cut that shows each capability's starting state, action and visible consequence.
  - Uses · guide (internal)
  - Read first: [Edit the actual footage and sound](<editing.md>).
  - Read as needed: [Record a real interface demonstration](<editing/record-a-demo.md>), [Plan a shot from both ends](<films/frame-a-shot.md>).
- [Make and check a generated shot](<assets/check-generated-motion.md>) · `assets/check-generated-motion` <a id="method-assets/check-generated-motion"></a>
  Use it when a shot is generated from an image, to check the starting image and to control motion, identity and the join of first and last frames.
  - Uses · guide (internal)
  - Read first: [Make an asset that belongs in its destination](<assets.md>).
  - Read as needed: [Watch the delivered film and inspect difficult joins](<films/check-a-render.md>).
- [Make and check a still or keyframe](<assets/make-and-check-a-still.md>) · `assets/make-and-check-a-still` <a id="method-assets/make-and-check-a-still"></a>
  Use it to make a still or keyframe from rough frames and a small style test, composing corresponding frames together and repairing a local flaw by editing the affected region.
  - Uses · guide (internal)
  - Read first: [Make an asset that belongs in its destination](<assets.md>).
- [Make color one cue for a meaning](<colour/meaning-and-context.md>) · `colour/meaning-and-context` <a id="method-colour/meaning-and-context"></a>
  When colour marks a link, series, warning, category or product state and needs a second cue.
  - Uses · guide (internal)
  - Read first: [Choose color by role, perception and delivery](<colour.md>).
- [Make each page sequence readable on its own](<films/check-sequence-variants.md>) · `films/check-sequence-variants` <a id="method-films/check-sequence-variants"></a>
  Use it to give each beat a composed resting still and to check the light, reduced, narrow and no-script renditions of a page sequence.
  - Uses · guide (internal)
  - Read first: [Compose a sequence people can follow](<films.md>).
- [Map a colour to its destination gamut](<colour/map-gamut.md>) · `colour/map-gamut` <a id="method-colour/map-gamut"></a>
  Use it to keep a colour's role when the output has less room for chroma, comparing the authored value with the token build and the rendered result.
  - Uses · guide (internal)
  - Read first: [Choose color by role, perception and delivery](<colour.md>).
  - Read as needed: [Build a perceptual ramp before assigning roles](<colour/build-a-ramp.md>), [Form and repair a design system](<system.md>).
- [Measure a web performance problem where it occurs](<web/performance.md>) · `web/performance` <a id="method-web/performance"></a>
  Use it to measure a web performance problem on the emitted page and the affected journey and to find the real bottleneck.
  - Uses · guide (internal)
  - Read first: [Carry a design through the web build](<web.md>).
  - Read as needed: [Design motion that helps people use the interface](<animate.md>), [Profile and repair motion in the browser](<animate/profile-a-frame.md>), [Spend rendering work where the reader can see it](<figures/debug-the-drawing-layer.md>), [Make typography carry the intended meaning](<type.md>).
- [Measure contrast on the surface that people read](<colour/contrast-wcag.md>) · `colour/contrast-wcag` <a id="method-colour/contrast-wcag"></a>
  Use it to measure the WCAG contrast ratio on the surface people read, starting from the weakest text or control pair.
  - Uses · guide (internal)
  - Read first: [Choose color by role, perception and delivery](<colour.md>).
  - Read as needed: [Design the same roles for a dark room](<colour/design-a-dark-palette.md>), [Compose and check a live visual region](<figures.md>), [Choose what material and light communicate](<surfaces.md>), [Make typography carry the intended meaning](<type.md>).
- [Measure the defect and read the whole treatment](<inspect/measure-and-look.md>) · `inspect/measure-and-look` <a id="method-inspect/measure-and-look"></a>
  Use it to measure a defect from bounding boxes, winning declarations and rendered text, and then to read the whole treatment.
  - Uses · guide (internal)
  - Read first: [Inspect an interface in its rendered context](<inspect.md>).
  - Read as needed: [Design motion that helps people use the interface](<animate.md>), [Review the current design independently](<independent.md>), [Judge the design through its working parts](<inspect/lenses.md>), [Check the page before judging its treatment](<inspect/sweep.md>), [Compare expressive variants of an interface](<variations.md>).
- [Move an anime.js 3 animation to version 4](<animate/animejs/migrate-animejs-3.md>) · `animate/animejs/migrate-animejs-3` <a id="method-animate/animejs/migrate-animejs-3"></a>
  Use it to translate a call written for version 3 into its anime.js 4 form.
  - Uses · guide (internal)
  - Read first: [Design motion that helps people use the interface](<animate.md>), [Find the anime.js 4 API for your task](<animate/animejs/api-v4.md>).
  - Read as needed: [Use tokens and reduced motion with anime.js](<animate/animejs/tokens-reduced-motion.md>).
- [Pause work and resume from the same state](<animate/pause-and-resume.md>) · `animate/pause-and-resume` <a id="method-animate/pause-and-resume"></a>
  Use it to suspend work when it goes offscreen or the reader pauses it, and to resume from the same state.
  - Uses · guide (internal)
  - Read first: [Design motion that helps people use the interface](<animate.md>), [Keep motion responsive when its input changes](<animate/interruption-reversal.md>).
  - Read as needed: [Choose what advances the motion](<animate/time-models.md>), [Choose what material and light communicate](<surfaces.md>).
- [Plan a shot from both ends](<films/frame-a-shot.md>) · `films/frame-a-shot` <a id="method-films/frame-a-shot"></a>
  Use it to plan a shot from rough frames at each beat and transition before any media is made.
  - Uses · guide (internal)
  - Read first: [Compose a sequence people can follow](<films.md>).
- [Prepare a model for its actual renderer](<assets/prepare-a-model.md>) · `assets/prepare-a-model` <a id="method-assets/prepare-a-model"></a>
  Use it to prepare a 3D model for the renderer it will actually run in, starting from the destination.
  - Uses · guide (internal)
  - Read first: [Make an asset that belongs in its destination](<assets.md>).
  - Read as needed: [Choose and budget a drawing layer](<figures/budget-a-scene.md>).
- [Preserve meaning as the layout changes](<responsive/order.md>) · `responsive/order` <a id="method-responsive/order"></a>
  Use it to keep the reading order, focus order and facts intact as the arrangement changes.
  - Uses · guide (internal)
  - Read first: [Recompose an interface without losing its task](<responsive.md>).
- [Preserve what the supplied asset already gets right](<assets/preserve-a-source.md>) · `assets/preserve-a-source` <a id="method-assets/preserve-a-source"></a>
  Use it when a supplied asset needs a change, to keep what is already right by editing locally and checking the whole result.
  - Uses · guide (internal)
  - Read first: [Make an asset that belongs in its destination](<assets.md>).
  - Read as needed: [Choose and diagnose a generation method](<generate.md>).
- [Profile and repair motion in the browser](<animate/profile-a-frame.md>) · `animate/profile-a-frame` <a id="method-animate/profile-a-frame"></a>
  Use it to find a slow or incorrect frame in the running interface and to check shared roles against the detection rules.
  - Uses · guide (internal)
  - Read first: [Design motion that helps people use the interface](<animate.md>), [Implement motion from the shared design](<animate/motion-implementation.md>).
  - Read as needed: [Carry a design through the web build](<web.md>).
- [Read and compare a diffusion graph](<generate/read-a-diffusion-graph.md>) · `generate/read-a-diffusion-graph` <a id="method-generate/read-a-diffusion-graph"></a>
  Use it to save the graph that ran with its inputs and output and compare two graphs by what changed.
  - Uses · guide (internal)
  - Read first: [Choose and diagnose a generation method](<generate.md>).
- [Read the reference for the qualities it supplies](<art-direction/read-the-reference.md>) · `art-direction/read-the-reference` <a id="method-art-direction/read-the-reference"></a>
  Use it to classify what a reference is for and carry forward only the qualities that role supplies.
  - Uses · guide (internal)
  - Read first: [Choose a visual direction from the actual brief](<art-direction.md>).
- [Read the run that actually produced the asset](<generate/record-a-run.md>) · `generate/record-a-run` <a id="method-generate/record-a-run"></a>
  Use it to read the execution that actually produced an output, including the submitted graph and its prompt identity.
  - Uses · guide (internal)
  - Read first: [Choose and diagnose a generation method](<generate.md>).
- [Read the type on the delivered surface](<type/check.md>) · `type/check` <a id="method-type/check"></a>
  Use it to read the type on the delivered surface in light, dark and reduced-motion states, with real zoom and spacing overrides.
  - Uses · guide (internal)
  - Read first: [Make typography carry the intended meaning](<type.md>).
  - Read as needed: [Check the page before judging its treatment](<inspect/sweep.md>).
- [Read timing and spring roles from the system](<animate/read-tokens.md>) · `animate/read-tokens` <a id="method-animate/read-tokens"></a>
  Use it to read shared interface timing and expressive character from the project's design tokens and to choose a spring or a tween.
  - Uses · guide (internal)
  - Read first: [Design motion that helps people use the interface](<animate.md>), [Implement motion from the shared design](<animate/motion-implementation.md>).
  - Read as needed: [Build a page animation with anime.js](<animate/animejs/guide.md>), [Choose feedback roles and timing](<animate/feedback-roles.md>), [Keep motion responsive when its input changes](<animate/interruption-reversal.md>), [Build a page animation with Motion](<animate/motion/guide.md>), [Compose and check a live visual region](<figures.md>), [Choose what material and light communicate](<surfaces.md>), [Carry a design through the web build](<web.md>).
- [Record a real interface demonstration](<editing/record-a-demo.md>) · `editing/record-a-demo` <a id="method-editing/record-a-demo"></a>
  Discover, rehearse and record a real browser workflow
  - Uses · guide (internal)
  - Read first: [Edit the actual footage and sound](<editing.md>).
  - Read as needed: [Verify the export and its viewing placement](<editing/check-delivery.md>), [Make a cut that shows what changed](<editing/form-a-cut.md>).
- [Render content in the appropriate output context](<web/content.md>) · `web/content` <a id="method-web/content"></a>
  Use it to render supplied content safely in the right output context, with the template dialect, escaping and missing values confirmed.
  - Uses · guide (internal)
  - Read first: [Carry a design through the web build](<web.md>).
  - Read as needed: [Keep dialogs and previews operable](<access/dialogs-previews.md>), [Make the browser task accessible](<access/web.md>), [Apply input states and transitions in CSS](<web/states.md>).
- [Resolve a token change through its build](<system/tokens.md>) · `system/tokens` <a id="method-system/tokens"></a>
  Use it to resolve a token change through its build, keeping source meaning and the selected identity ahead of a runtime preset.
  - Uses · guide (internal)
  - Read first: [Form and repair a design system](<system.md>).
- [Resolve each input from the source that owns it](<presentation/resolve-the-inputs.md>) · `presentation/resolve-the-inputs` <a id="method-presentation/resolve-the-inputs"></a>
  Use it to take each input from the source that owns it, keeping product truth, editorial choice, state, preference and visual treatment distinct.
  - Uses · guide (internal)
  - Read first: [Preserve meaning across presentations](<presentation.md>).
- [Reveal more without hiding the task](<controls/progressive-disclosure.md>) · `controls/progressive-disclosure` <a id="method-controls/progressive-disclosure"></a>
  Use it to put secondary detail beside the control that names it while the direct route stays available on touch, keyboard and pointer.
  - Uses · guide (internal)
  - Read first: [Design controls that work through the whole task](<controls.md>).
- [Reverse or retarget a control in flight](<animate/retarget-controls.md>) · `animate/retarget-controls` <a id="method-animate/retarget-controls"></a>
  Use it to handle a new input before the old transition finishes, for input-driven transitions and controls.
  - Uses · guide (internal)
  - Read first: [Design motion that helps people use the interface](<animate.md>), [Keep motion responsive when its input changes](<animate/interruption-reversal.md>).
  - Read as needed: [Implement motion from the shared design](<animate/motion-implementation.md>), [Read timing and spring roles from the system](<animate/read-tokens.md>), [Compose a sequence people can follow](<films.md>).
- [Separate a reflection from a state light](<surfaces/choose-reflection-or-emission.md>) · `surfaces/choose-reflection-or-emission` <a id="method-surfaces/choose-reflection-or-emission"></a>
  Use it to decide whether light depicts a scene, sets atmosphere, separates surfaces or signals a real interface state.
  - Uses · guide (internal)
  - Read first: [Choose what material and light communicate](<surfaces.md>).
- [Sequence steps and draw SVG with anime.js](<animate/animejs/timelines-svg.md>) · `animate/animejs/timelines-svg` <a id="method-animate/animejs/timelines-svg"></a>
  Use it when order is information, to build timelines, time positions, staggers and drawn geometry with anime.js 4.
  - Uses · guide (internal)
  - Read first: [Design motion that helps people use the interface](<animate.md>), [Build a page animation with anime.js](<animate/animejs/guide.md>).
  - Read as needed: [Use tokens and reduced motion with anime.js](<animate/animejs/tokens-reduced-motion.md>), [Keep motion responsive when its input changes](<animate/interruption-reversal.md>), [Show what happens first](<animate/temporal-hierarchy.md>), [Choose what advances the motion](<animate/time-models.md>), [Choose a visual direction from the actual brief](<art-direction.md>), [Compose and check a live visual region](<figures.md>), [Compose a sequence people can follow](<films.md>).
- [Set the expressive range and pace of a page](<art-direction/expressive-scale.md>) · `art-direction/expressive-scale` <a id="method-art-direction/expressive-scale"></a>
  Use it to set a floor for what is present at rest and a ceiling for how far expression may rise on a page.
  - Uses · guide (internal)
  - Read first: [Choose a visual direction from the actual brief](<art-direction.md>).
- [Set type hierarchy, measure and rhythm](<type/hierarchy.md>) · `type/hierarchy` <a id="method-type/hierarchy"></a>
  Use it to build hierarchy from the relationships between a few distinguishable levels, with measure and rhythm.
  - Uses · guide (internal)
  - Read first: [Make typography carry the intended meaning](<type.md>).
- [Set visual weight from meaning](<layout/weight.md>) · `layout/weight` <a id="method-layout/weight"></a>
  Use it to set visual weight from what the page is for, deciding what someone should recognise first, compare, read or act on.
  - Uses · guide (internal)
  - Read first: [Compose meaning in space](<layout.md>).
- [Shape sound around what the viewer hears and sees](<editing/shape-sound.md>) · `editing/shape-sound` <a id="method-editing/shape-sound"></a>
  Use it to choose silence, effects, music or narration from the brief and to stage sound alongside visual attention.
  - Uses · guide (internal)
  - Read first: [Edit the actual footage and sound](<editing.md>).
- [Show that a rendered check catches the defect](<inspect/check-failure-controls.md>) · `inspect/check-failure-controls` <a id="method-inspect/check-failure-controls"></a>
  Use it to show that a check catches the defect it is meant to, by running it on a fixture that contains the defect and then on the real input.
  - Uses · guide (internal)
  - Read first: [Inspect an interface in its rendered context](<inspect.md>).
- [Show what happens first](<animate/temporal-hierarchy.md>) · `animate/temporal-hierarchy` <a id="method-animate/temporal-hierarchy"></a>
  Use it to decide what becomes visible when, so order expresses cause, comparison, anticipation or a shift of attention.
  - Uses · guide (internal)
  - Read first: [Design motion that helps people use the interface](<animate.md>).
  - Read as needed: [Give expressive motion a purpose](<animate/expressive-motion.md>), [Keep repeated and pending responses useful](<animate/frequency-and-pending.md>), [Keep motion responsive when its input changes](<animate/interruption-reversal.md>), [Implement motion from the shared design](<animate/motion-implementation.md>), [Give control motion a clear job](<animate/productive-motion.md>), [Choose a visual direction from the actual brief](<art-direction.md>), [Compose a sequence people can follow](<films.md>).
- [Spend rendering work where the reader can see it](<figures/debug-the-drawing-layer.md>) · `figures/debug-the-drawing-layer` <a id="method-figures/debug-the-drawing-layer"></a>
  Use it to spend rendering work where the reader can see it, keeping optional heavy initialisation from delaying essential text and controls.
  - Uses · guide (internal)
  - Read first: [Compose and check a live visual region](<figures.md>).
- [Stage the action and protect the reading plane](<films/design-the-shot.md>) · `films/design-the-shot` <a id="method-films/design-the-shot"></a>
  Use it to stage the focal subject, the change and the framing together and to keep the reading plane clear.
  - Uses · guide (internal)
  - Read first: [Compose a sequence people can follow](<films.md>).
  - Read as needed: [Choose a construction for the visible change](<films/choose-a-mechanism.md>), [Plan a shot from both ends](<films/frame-a-shot.md>).
- [Start from the creative result the task needs](<creative-work.md>) · `creative-work` <a id="method-creative-work"></a>
  Create or assess the requested design against its brief and original sources.
  - Uses · guide (internal)
  - Read first: [Carry meaning from the source to the rendered design](<design.md>).
- [Store color tokens by job](<colour/token-roles.md>) · `colour/token-roles` <a id="method-colour/token-roles"></a>
  Use it to decide what each colour token means and which storage space and fallback the build actually delivers.
  - Uses · guide (internal)
  - Read first: [Choose color by role, perception and delivery](<colour.md>).
  - Read as needed: [Map a colour to its destination gamut](<colour/map-gamut.md>).
- [Study a complete reference before carrying its craft into the cut](<editing/read-a-reference.md>) · `editing/read-a-reference` <a id="method-editing/read-a-reference"></a>
  Use it to watch a complete reference in context and decide what its craft contributes before carrying it into the cut.
  - Uses · guide (internal)
  - Read first: [Edit the actual footage and sound](<editing.md>).
- [Tell lightness, brightness and chroma apart](<colour/compare-perception.md>) · `colour/compare-perception` <a id="method-colour/compare-perception"></a>
  When two samples have similar numbers and look different, or a review mixes physical light with perceived colour.
  - Uses · guide (internal)
  - Read first: [Choose color by role, perception and delivery](<colour.md>).
  - Read as needed: [Choose what material and light communicate](<surfaces.md>).
- [Test translucency and texture where content moves](<surfaces/check-the-surface.md>) · `surfaces/check-the-surface` <a id="method-surfaces/check-the-surface"></a>
  Use it to test whether translucency and texture earn their cost over moving content, and to make the fallback legible.
  - Uses · guide (internal)
  - Read first: [Choose what material and light communicate](<surfaces.md>).
- [Trace a design problem to its owning source](<system/consumers.md>) · `system/consumers` <a id="method-system/consumers"></a>
  Use it to trace a design problem to the identity, shared component or page that owns it and to follow its impact.
  - Uses · guide (internal)
  - Read first: [Form and repair a design system](<system.md>).
- [Tune density and the space between things](<layout/density.md>) · `layout/density` <a id="method-layout/density"></a>
  Use it to set how much useful meaning each view carries for its task and to tune the small relationships between things.
  - Uses · guide (internal)
  - Read first: [Compose meaning in space](<layout.md>).
- [Turn direction into visible decisions](<art-direction/turn-direction-into-design.md>) · `art-direction/turn-direction-into-design` <a id="method-art-direction/turn-direction-into-design"></a>
  Use it to turn an accepted direction into the visible decisions implementation needs, such as hierarchy, typography, colour and material.
  - Uses · guide (internal)
  - Read first: [Choose a visual direction from the actual brief](<art-direction.md>).
  - Read as needed: [Set the expressive range and pace of a page](<art-direction/expressive-scale.md>).
- [Use a grid and decide where to depart from it](<layout/grid.md>) · `layout/grid` <a id="method-layout/grid"></a>
  Use it to compose the available space with related edges, tracks and a reading measure, and to decide deliberately where to depart from the grid.
  - Uses · guide (internal)
  - Read first: [Compose meaning in space](<layout.md>).
- [Use a reference board to develop an open direction](<art-direction/develop-an-open-direction.md>) · `art-direction/develop-an-open-direction` <a id="method-art-direction/develop-an-open-direction"></a>
  While the direction is still undecided and a reference board can help choose it.
  - Uses · guide (internal)
  - Read first: [Choose a visual direction from the actual brief](<art-direction.md>).
- [Use APCA to diagnose a hard-to-read pair](<colour/contrast-apca.md>) · `colour/contrast-apca` <a id="method-colour/contrast-apca"></a>
  Use it when a pair passes WCAG and still reads poorly, as research context for size, weight and polarity; report WCAG conformance separately.
  - Uses · guide (internal)
  - Read first: [Choose color by role, perception and delivery](<colour.md>).
- [Use browser scroll timelines and arrival observers](<animate/scroll/native-scroll.md>) · `animate/scroll/native-scroll` <a id="method-animate/scroll/native-scroll"></a>
  Use it to build scroll-driven and arrival effects with CSS scroll timelines and Intersection Observer instead of a library.
  - Uses · guide (internal)
  - Read first: [Design motion that helps people use the interface](<animate.md>), [Build a scroll-linked effect or one-time arrival](<animate/scroll/guide.md>).
  - Read as needed: [Make the browser task accessible](<access/web.md>), [Give expressive motion a purpose](<animate/expressive-motion.md>), [Implement motion from the shared design](<animate/motion-implementation.md>), [Choose the lightest animation mechanism](<animate/motion-toolchain.md>), [Build a page animation with Motion](<animate/motion/guide.md>), [Diagnose a Motion animation](<animate/motion/practical-tips.md>), [Read timing and spring roles from the system](<animate/read-tokens.md>), [Design the reduced-motion alternative](<animate/reduced-motion.md>), [Compose a sequence people can follow](<films.md>), [Inspect an interface in its rendered context](<inspect.md>), [Carry a design through the web build](<web.md>).
- [Use the Motion JavaScript API in a component](<animate/motion/islands-api.md>) · `animate/motion/islands-api` <a id="method-animate/motion/islands-api"></a>
  Use it for the framework-agnostic Motion calls an island makes.
  - Uses · guide (internal)
  - Read first: [Design motion that helps people use the interface](<animate.md>), [Build a page animation with Motion](<animate/motion/guide.md>).
  - Read as needed: [Build a page animation with anime.js](<animate/animejs/guide.md>), [Choose feedback roles and timing](<animate/feedback-roles.md>), [Keep motion responsive when its input changes](<animate/interruption-reversal.md>), [Implement motion from the shared design](<animate/motion-implementation.md>), [Choose the lightest animation mechanism](<animate/motion-toolchain.md>), [Convert design tokens to Motion options](<animate/motion/token-presets.md>), [Pause work and resume from the same state](<animate/pause-and-resume.md>), [Give control motion a clear job](<animate/productive-motion.md>), [Read timing and spring roles from the system](<animate/read-tokens.md>), [Reverse or retarget a control in flight](<animate/retarget-controls.md>), [Build a scroll-linked effect or one-time arrival](<animate/scroll/guide.md>), [Show what happens first](<animate/temporal-hierarchy.md>), [Choose what advances the motion](<animate/time-models.md>), [Design controls that work through the whole task](<controls.md>), [Compose and check a live visual region](<figures.md>), [Choose what material and light communicate](<surfaces.md>), [Carry a design through the web build](<web.md>).
- [Use the review browser for what it can observe](<inspect/inspect-the-browser.md>) · `inspect/inspect-the-browser` <a id="method-inspect/inspect-the-browser"></a>
  Use it to choose a browser route by the claim it can prove and to read the capabilities it actually exposes.
  - Uses · guide (internal)
  - Read first: [Inspect an interface in its rendered context](<inspect.md>).
- [Use tokens and reduced motion with anime.js](<animate/animejs/tokens-reduced-motion.md>) · `animate/animejs/tokens-reduced-motion` <a id="method-animate/animejs/tokens-reduced-motion"></a>
  Use it to turn motion tokens into anime.js parameters, route reduced motion into an island and clean up afterwards.
  - Uses · guide (internal)
  - Read first: [Design motion that helps people use the interface](<animate.md>), [Build a page animation with anime.js](<animate/animejs/guide.md>).
  - Read as needed: [Make the browser task accessible](<access/web.md>), [Choose feedback roles and timing](<animate/feedback-roles.md>), [Implement motion from the shared design](<animate/motion-implementation.md>), [Build a page animation with Motion](<animate/motion/guide.md>), [Convert design tokens to Motion options](<animate/motion/token-presets.md>), [Give control motion a clear job](<animate/productive-motion.md>), [Profile and repair motion in the browser](<animate/profile-a-frame.md>), [Read timing and spring roles from the system](<animate/read-tokens.md>), [Design the reduced-motion alternative](<animate/reduced-motion.md>), [Carry a design through the web build](<web.md>).
- [Verify the export and its viewing placement](<editing/check-delivery.md>) · `editing/check-delivery` <a id="method-editing/check-delivery"></a>
  Use it before delivery, to probe the exported file for streams, duration and colour, and to watch and listen to it where it will be read.
  - Uses · guide (internal)
  - Read first: [Edit the actual footage and sound](<editing.md>).
- [Watch the delivered film and inspect difficult joins](<films/check-a-render.md>) · `films/check-a-render` <a id="method-films/check-a-render"></a>
  Use it to watch the delivered encode at intended speed and inspect joins, masks, glyphs and the ending against the requested qualities.
  - Uses · guide (internal)
  - Read first: [Compose a sequence people can follow](<films.md>).
- [Write one generation request from its sources](<generate/write-a-request.md>) · `generate/write-a-request` <a id="method-generate/write-a-request"></a>
  Use it to write one generation request from the agreed treatment and the shot's record.
  - Uses · guide (internal)
  - Read first: [Choose and diagnose a generation method](<generate.md>).
  - Read as needed: [Read the run that actually produced the asset](<generate/record-a-run.md>).

## Licences that travel with the guides

- [web](<web/attribution/LICENSE>)
- [colour](<colour/LICENSE>)
- [figures](<figures/attribution/LICENSE>)
- [animejs](<animate/animejs/LICENSE>)
- [motion](<animate/motion/LICENSE>)
- [scroll](<animate/scroll/LICENSE>)
