# Agent Work

Package ID: `pale.agent-work` · [Manifest](package.toml)

Write instructions, plan and delegate work, manage context, diagnose runs and evaluate agents and their host tools.

Find the title or path without `.md`. Read the shared guides and those for your use. An internal guide supports another entry. A workspace selects exported uses.

## Guides

- [Check recurring behaviour after an AI-assisted change](<regression.md>) · `regression` <a id="method-regression"></a>
  Check recurring behaviour after an AI-assisted change, allowing harmless variation while testing state, tool actions, cost and latency.
- [Decide when an agent helps](<agents.md>) · `agents` <a id="method-agents"></a>
  Decide when an agent helps, how to divide its work, which tools it needs and how to check the result.
  - Read as needed: [Design the tools and controls around an agent](<harness.md>), [Plan work across owners, reviews or sessions](<plan.md>), [Check recurring behaviour after an AI-assisted change](<regression.md>).
- [Decide whether to repeat an agent's work](<loops.md>) · `loops` <a id="method-loops"></a>
  Decide whether an agent's work should repeat, how to measure progress and when it must stop.
  - Uses · guide, task
- [Decide whether work can run unattended](<unattended.md>) · `unattended` <a id="method-unattended"></a>
  Decide whether work can run unattended by checking its objective, tools, permissions, budgets, stopping conditions and recovery.
- [Design a temporary workflow for one task](<temporary-workflow.md>) · `temporary-workflow` <a id="method-temporary-workflow"></a>
  Decide whether repeated steps need a temporary workflow, define its limits and finish or propose reuse.
  - Uses · guide, task
- [Design an agent's character](<persona.md>) · `persona` <a id="method-persona"></a>
  Design an agent's character from its relationship with users, voice, limits and responses under pressure.
  - Uses · guide, task
- [Design the tools and controls around an agent](<harness.md>) · `harness` <a id="method-harness"></a>
  Design what an agent can observe and do, with tools that enforce permissions, limits and recovery.
  - Uses · guide, task
  - For the task, first read [Decide whether work can run unattended](<unattended.md>), [Keep required context visible](<context-inputs.md>).
- [Find a reusable lesson in completed work](<learning.md>) · `learning` <a id="method-learning"></a>
  Find a reusable lesson in completed work and propose its home, scope and checks before adoption.
  - Uses · guide, task
  - For the task, first read [Review your own result before handing it back](<self-review.md>).
- [Find where an agent run went wrong](<diagnose.md>) · `diagnose` <a id="method-diagnose"></a>
  Trace an agent run from request to result, find its first unsupported step and propose recovery within the available evidence and permissions.
  - Uses · guide, task
- [Find why instructions were missed or context became costly](<context.md>) · `context` <a id="method-context"></a>
  Find why an instruction was missed or context became costly, keeping required sources and completion criteria reachable.
  - Uses · guide, task
  - For the task, first read [Keep required context visible](<context-inputs.md>).
- [Keep required context visible](<context-inputs.md>) · `context-inputs` <a id="method-context-inputs"></a>
  Check which sources reached each person or agent, especially when work waits, permission changes or a smaller task can still proceed.
- [Operate an agent over time](<operate.md>) · `operate` <a id="method-operate"></a>
  Operate an agent over time with clear ownership, permissions, observations, change checks and incident recovery.
- [Plan work across owners, reviews or sessions](<plan.md>) · `plan` <a id="method-plan"></a>
  Plan work that crosses owners, reviews or sessions. Establish what each person needs from the others and how they can continue.
  - Uses · guide, task
  - For the task, first read [Give the next worker enough context to continue](<../engineering/handoff.md>).
- [Review a workspace configuration change](<workspace.md>) · `workspace` <a id="method-workspace"></a>
  Review a workspace change, recover an unavailable installation and check which copy the host loads.
  - Uses · guide, task
  - Read first: [Operate an agent over time](<operate.md>).
- [Review your own result before handing it back](<self-review.md>) · `self-review` <a id="method-self-review"></a>
  Review your own result for correctness, completeness, clarity and unsupported claims before handing it back.
- [Split work and brief the people doing it](<delegate.md>) · `delegate` <a id="method-delegate"></a>
  Split work into useful parts, brief each worker with the request and approvals, and check the combined result.
  - Uses · guide, task
  - For the task, first read [Give the next worker enough context to continue](<../engineering/handoff.md>).
- [Write an instruction an agent can follow](<instructions.md>) · `instructions` <a id="method-instructions"></a>
  Write a self-contained instruction with the outcome, sources, permissions and a clear finish; return the improved draft.
  - Uses · guide, task
  - Read as needed: [Find where an agent run went wrong](<diagnose.md>).

## Tasks

- [Check how an agent session resumes, compacts and closes](<sessions.md>) · `sessions` <a id="method-sessions"></a>
  Check how an agent session resumes, compacts and closes through its actual host.
  - Read first: [Keep required context visible](<context-inputs.md>).
- [Decide whether to repeat an agent's work](#method-loops)
- [Design a temporary workflow for one task](#method-temporary-workflow)
- [Design an agent's character](#method-persona)
- [Design the tools and controls around an agent](#method-harness)
- [Find a reusable lesson in completed work](#method-learning)
- [Find where an agent run went wrong](#method-diagnose)
- [Find why instructions were missed or context became costly](#method-context)
- [Plan work across owners, reviews or sessions](#method-plan)
- [Review a search for better instructions](<instruction-search.md>) · `instruction-search` <a id="method-instruction-search"></a>
  Review how a search for better instructions uses examples, tests a draft and keeps it separate from the instructions in use.
  - Read first: [Check recurring behaviour after an AI-assisted change](<regression.md>).
- [Review a workspace configuration change](#method-workspace)
- [Split work and brief the people doing it](#method-delegate)
- [Write an instruction an agent can follow](#method-instructions)
