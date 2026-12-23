+++
description = "Decide when an agent helps, how to divide its work, which tools it needs and how to check the result."
see_also = [{ scope = "local", resource_id = "harness" }, { scope = "local", resource_id = "regression" }, { scope = "local", resource_id = "plan" }]

[guide]
+++

# Decide when an agent helps

Use an agent when a task needs judgment across changing evidence or conditional actions. Start by comparing four ways to do the work: a direct deterministic operation, an expert working with assistance, an agent carrying out a defined task, and repeated or unattended autonomous work. Mechanical transformations belong in ordinary code; consequential decisions still belong to whoever has the right to make them.

Compare how much inputs vary, how completion can be observed, the cost of an error, required permissions, available tools, context needed, reversibility, independent verification and coordination effort. Choose an agent only when the outcome and stopping point are clear, the tools it needs actually work, success can be distinguished from a plausible answer, and recovery suits the possible effects.

Split the work where dependencies, context, risks or checks differ. A specialist should contribute a distinct judgment; each round of a loop should bring new evidence that can support progress. Keep mechanical rules in deterministic components and use model judgment where ambiguity remains. Match evaluation to the consequences and recurrence of the behaviour. Self-review is useful advice; important results need an independent check.

In the proposed plan or reply, name the chosen approach and why, the capabilities and checks it needs, how the work divides, decisions that need a person, risks and facts needed to resume. Use the invocation's actual model, provider, session, tools, observations and actions when assessing what ran.

## Choose a guide

| When the next question is… | Follow it here |
| --- | --- |
| How will the agent detect a change or recover from a failed action? | [Design the tools and controls around an agent](harness.md) |
| Would the same mistake recur after an instruction or tool change? | [Check recurring behaviour after an AI-assisted change](regression.md) |
| What can the next owner or session pick up? | [Plan work across owners, reviews or sessions](plan.md) |

**Would the answer change what you do next?** A new source, an unexpected result or a change of permission can make another method useful halfway through the task. Follow the question it raises within the agreed scope, then bring the finding back to the original decision.

## Worked example

Suppose you have to check the links in a guide and explain one surprising destination. Run the repository’s link check. The address works. Did the article move, or does the new page describe a different product?

If the same article moved, a verified new address may settle the question. If a different product took its place, examine the claim that depends on the link. Tell the reader which claim still holds. Give another team the source and proposed correction when the page is theirs.

## Before handing off

- [ ] Is the result clear, with a way to establish that it works?
- [ ] Does the division of work follow its dependencies, effects and checks?
- [ ] Has the actual result been checked before widening the workflow?
