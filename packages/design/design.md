+++
description = "Carry source meaning through design intent, shared roles and the medium's implementation into an inspected result."

[guide]
exposure = "internal"
+++

# Carry meaning from the source to the rendered design

Design is a set of working methods for turning a subject and an intended experience into a visible, usable result. The brief, accepted direction and selected references supply its character. These methods help construct and judge that result, and each project brings its own palette, material metaphor, page template and story form.

Think of the design system as a compiler. Suppose a catalogue marks an item as reserved. What must somebody understand before trying to borrow it? The source supplies its status. The designer chooses how a person recognises it. A shared role can carry the treatment into a list, a detail view and a printed slip. Try one available item and one reserved item in each. Can somebody tell them apart when colour, motion or interaction is missing?

```mermaid
flowchart TD
    A["Source fact"] --> B["What should the reader recognise?"]
    B --> C["Shared roles and tokens"]
    B --> D["Authored image or scene"]
    C --> E["Composition and interaction"]
    D --> E
    E --> F["Inspect the result in its intended setting"]
```

A token holds a shared design value. A scene can have its own geometry. Keep facts with their source. Check who owns the drawing and who controls the right to use it.

1. **Meaning stays intact.** Preserve identity, values, units, qualifications, sources, rights, status, ownership and destinations as the form changes. Presentation resolves meaning; it never invents the facts needed to fill a composition.
2. **Shared behavior has one owner.** Keep access, focus, dismissal, feedback and recurring interaction rules consistent within the system that owns them. A shared component or runtime contract carries those rules to its consumers; local styling must not quietly change their behavior.
3. **Identity has more than one axis.** Type, geometry, composition, material, light and motion can make a treatment recognizable. Color is one coordinate. Subjects can share mechanics and still look different, and a distinct identity needs more than a new palette.
4. **Restraint keeps intended presence.** Control competing emphasis without deleting the character, atmosphere or expressive moment the brief asks for. Density comes from hierarchy and grouping, and space has a purpose. Where the brief declares an expressive range, meet its minimum presence and stay within its maximum intensity; falling below the floor fails too. Within that range, use what the work needs.
5. **Design the supported forms.** Light, dark, reduced motion, narrow and wide layouts, input and capability fallbacks preserve the task and meaning through deliberate composition. Use the product's actual supported combinations. A publication falls back to its complete static document, and an application falls back to an honest unavailable state; design each for its own case.
6. **Choose the medium and clock deliberately.** Reader input, a played response, a slow living field and an authored film have different timing and delivery needs. Reuse a source's useful construction while preserving its selected role. Engine constraints govern execution; an engine's aesthetic defaults do not replace the brief.
7. **Inspect what was made.** A specification, source check, isolated specimen, rendered result, completed interaction and owner approval establish different things. Look at the actual consuming surface, compare it with the intended result and fix defects where they originate. Passing checks does not supply a creative verdict or approval to publish.

When requirements seem to conflict, protect source meaning and access, establish the actual runtime constraint, then resolve identity and local expression from the accepted brief. Preserve both sides of a real design tension while comparing treatments. Keep a page-specific judgment on its page, and make a small repair within the settled direction. Use existing authorization and hold only work that depends on a genuinely unresolved owner decision.
