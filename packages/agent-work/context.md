+++
description = "Find why an instruction was missed or context became costly, keeping required sources and completion criteria reachable."

[guide]

[task]
uses = [{ scope = "local", resource_id = "context-inputs" }]
outputs = ["In the reply: why the instruction was missed and the smallest fix, or how much context the host loads and what could go, with what was not checked."]
+++

# Find why instructions were missed or context became costly

What did the user need to decide? If the agent missed an instruction, [follow it from the brief to the decision](#diagnose-routing-before-trimming). If the concern is cost or repetition, [measure what the host supplied](#measure-the-context-in-use) before proposing cuts.

## Diagnose routing before trimming

A library’s old catalogue has 600 entries, one per copy. The agent opens the import guide, counts 600 entries in the new catalogue and reports that every copy is accounted for. The atlas is missing. Another copy appears twice.

**What did the agent have when it accepted the count?** Trace the instructions in force, the skill descriptions the host showed, the skill chosen and the passages and evidence that reached the agent. Check for a trigger that fits too many tasks, a broken link, a missed source or an optional step treated as compulsory.

With only the totals, the agent could say how many entries there were. To check which copies made it across, it needed both lists. First check the assessment itself. Would it give full marks to a report of a complete import even with the atlas missing? Would it penalise the agent for counting rows when the librarian asked only for the size of the catalogue?

```mermaid
flowchart TD
    A{"Does the assessment test the task?"} -->|No| B["Correct the assessment"]
    A -->|Yes| C{"Could the agent check the facts?"}
    C -->|No| D["Find permitted evidence or leave the claim open"]
    C -->|Yes| E{"Did the guidance reach the agent?"}
    E -->|No| F["Trace selection, links and delivery"]
    E -->|Yes| G{"Did the agent recognise when to use it?"}
    G -->|No| H["Try a cue at the decision"]
    G -->|Yes| I{"Could the guidance settle the question?"}
    I -->|No| J["Improve the method or example"]
    I -->|Yes| K["Compare the decision, attempt and actual effect"]
```

Treat each explanation as a possibility to check. If the agent looked for the passage about matching copy numbers and missed it, try linking to it where the reader checks the count. If the agent had the passage and both lists, try showing how a duplicate can conceal an omission. If it identified the missing copy and requested a repair, could the importer restore just that copy? A missing account of the attempt leaves the cause open.

A librarian asks which copy numbers are missing. The agent identifies the missing atlas. **Who thought to ask?** Check the brief, index, reminders and earlier replies. What had the agent noticed before the first hint? Who proposed the check and chose the repair? If the exchange is missing, leave those questions open. Once the agent has seen this example, a second catalogue with different numbers may only test recall. For an unaided attempt, keep a genuinely unfamiliar case out of the guidance and check what the host passed on.

Make the smallest change the evidence supports where the problem arose. Preserve instruction priority, permissions, required sources and checks. Compare fresh attempts with the original and revised guidance under the same conditions. Check that neither attempt receives the other’s answer. Vary one clue at a time. If you change when the guidance appears, include a nearby task that should take another route, such as measuring the size of the catalogue. Compare the routes, avoidable work and delivered results. For design work, compare the rendered results with the same selected originals and states.

## Measure the context in use

Separate the authored library, the selected and rendered files and what the model received. Identify the profile, host, point in the turn, file versions and content actually loaded or injected. Count physical copies, distinct bodies and repeated meanings separately. A skill on disk may never have reached the model.

Measure each component in bytes or tokens, naming the method, scope and tokenizer or model. Use host observations for actual spend and free space. Label estimates when those observations are unavailable. Look for repeated instructions, unnecessary intermediate files and material that contributed little to the task.

Propose removals unless already authorised to make them. For each cut, keep the owning source and its exceptions. Check that the reader can still find what they need and finish the work to the same standard.

## Compare ways of finding the same context

Before the comparison, fix the questions, source revision, permitted disclosure, model and available tools, answer criteria and failure conditions. Use equivalent tasks with the same available evidence. In the comparison, show which sources and tools each variant reached, its coverage and failures, and the context that reached the model. A smaller answer or cheaper run must still satisfy the same task.

Measure setup and maintenance separately from each answer. Include compiling or indexing reusable context and refreshing it after an owner update. Distinguish cold and warm runs, cache reuse and repeated searches for the same information. Use observed tokens and elapsed time where available; label estimates and their scope. An amortised cost needs its setup cost, number of answers, refresh schedule and per-answer assumptions beside it.

Judge unsupported inferences, missing or stale facts, mistakes about who can decide and disclosure failures against the fixed criteria. Keep a failure that makes an answer unusable separate from time or token savings. Report setup and per-task cost, quality and coverage together. Label an isolated baseline observation as such until there is a comparable experiment. Check permissions and actual actions separately from the context-cost result.

Return to the user’s decision. Show where the instruction went astray and which correction worked, or what you measured and whether the cut preserves the result. Say what remains a proposal and which checks are still open.

## Before handing off

- [ ] Does the correction explain the reported failure on the actual host and task?
- [ ] Can the worker still reach every source and instruction the task needs?
- [ ] Does the result distinguish what was measured from what still needs a real run?
