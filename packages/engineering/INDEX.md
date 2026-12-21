# Engineering

Package ID: `pale.engineering` · [Manifest](package.toml)

Make and review code changes, investigate failures, choose tests and work with the languages and frameworks a repository uses.

Find the title or path without `.md`. Read the shared guides and those for your use. An internal guide supports another entry. A workspace selects exported uses.

## Guides

- [Build web interfaces around browser behaviour](<web.md>) · `web` <a id="method-web"></a>
  Build and review browser interfaces and content.
  - Uses · guide, stack
  - Read first: [Change code so it fits](<change.md>).
  - A read-only specialist for this stack uses the guide on this page.
- [Change code so it fits](<change.md>) · `change` <a id="method-change"></a>
  Understand a code change, fit it to its callers and check the whole result.
  - Uses · guide, role, policy
  - Read as needed: [Make failures useful to the caller](<error-handling.md>), [Keep responses timely and data fresh](<response-time.md>), [Trace a security risk to the action it can reach](<security.md>).
  - For the role, follow this reasoning order: [Understand the change and what depends on it](<change/impact.md>) (policy) → [Keep the guarantees the change must respect](<change/constraints.md>) (policy) → [Choose the simplest complete solution](<change/choice.md>) (policy) → [Choose checks that can catch the failure](<testing.md>) (policy) → [Review a change](<review.md>) (policy) → [Make unfinished work and accepted limits explicit](<change/limits.md>) (policy).
- [Check JPA queries, transactions and managed state](<spring-data-jpa.md>) · `spring-data-jpa` <a id="method-spring-data-jpa"></a>
  Review Spring Data JPA where the project uses it for persistence.
  - Uses · guide, stack
  - Read first: [Check the Spring service that actually runs](<spring.md>).
  - The stack extends [Check the Spring service that actually runs](<spring.md>).
  - A read-only specialist for this stack uses the guide on this page.
- [Check PyTorch training, evaluation and recovery](<pytorch.md>) · `pytorch` <a id="method-pytorch"></a>
  Review PyTorch training when PyTorch is a dependency or is selected in project configuration.
  - Uses · guide, stack
  - Read first: [Write Python with explicit inputs and cleanup](<python.md>).
  - The stack extends [Write Python with explicit inputs and cleanup](<python.md>).
  - A read-only specialist for this stack uses the guide on this page.
- [Check state-machine transitions, completion and recovery](<spring-statemachine.md>) · `spring-statemachine` <a id="method-spring-statemachine"></a>
  Review Spring Statemachine where the project uses its state graph and dependencies. Select persistence guidance separately.
  - Uses · guide, stack
  - Read first: [Check the Spring service that actually runs](<spring.md>).
  - The stack extends [Check the Spring service that actually runs](<spring.md>).
  - A read-only specialist for this stack uses the guide on this page.
- [Check the Spring service that actually runs](<spring.md>) · `spring` <a id="method-spring"></a>
  Review a Spring Framework or Spring Boot service using its actual dependencies and configuration.
  - Uses · guide, stack
  - Read first: [Model Java states and dependencies explicitly](<java.md>).
  - The stack extends [Model Java states and dependencies explicitly](<java.md>).
  - A read-only specialist for this stack uses the guide on this page.
- [Check TypeScript types against runtime data](<typescript.md>) · `typescript` <a id="method-typescript"></a>
  Check TypeScript types against runtime data and review JavaScript or TypeScript caller failures.
  - Uses · guide, role, stack
  - Read first: [Change code so it fits](<change.md>).
  - The role extends [Review a change](<review.md>).
  - For this role, follow the specialist reading for the stack on this page.
  - A read-only specialist for this stack uses the guide on this page.
- [Check Zola templates, content and generated pages](<zola.md>) · `zola` <a id="method-zola"></a>
  Build and review Zola sites with the template engine version they use.
  - Uses · guide, role, stack
  - Read first: [Change code so it fits](<change.md>).
  - The role extends [Review a change](<review.md>).
  - For this role, follow the specialist reading for the stack on this page.
  - A read-only specialist for this stack uses the guide on this page.
- [Establish what actually ran](<execution.md>) · `execution` <a id="method-execution"></a>
  Connect a claim to the actual command, inputs and structured result, including child tasks, restoration and cleanup.
- [Give React state, effects and async work clear owners](<react.md>) · `react` <a id="method-react"></a>
  Review React behavior when React is a dependency or is selected in project configuration.
  - Uses · guide, role, stack
  - Read first: [Build web interfaces around browser behaviour](<web.md>).
  - The role extends [Review a change](<review.md>).
  - For this role, follow the specialist reading for the stack on this page.
  - The stack extends [Build web interfaces around browser behaviour](<web.md>).
  - A read-only specialist for this stack uses the guide on this page.
- [Give the next worker enough context to continue](<handoff.md>) · `handoff` <a id="method-handoff"></a>
  Pass on the task, sources and permissions. Decide when a diagnosis helps the next worker and when it would give away what they should find unaided.
  - Uses · guide, task
- [Keep C++ ownership and lifetimes explicit](<cpp.md>) · `cpp` <a id="method-cpp"></a>
  Write and review C and C++ code.
  - Uses · guide, role, stack
  - Read first: [Change code so it fits](<change.md>).
  - The role extends [Review a change](<review.md>).
  - For this role, follow the specialist reading for the stack on this page.
  - A read-only specialist for this stack uses the guide on this page.
- [Keep responses timely and data fresh](<response-time.md>) · `response-time` <a id="method-response-time"></a>
  Measure response-time distributions and data age under realistic load, then improve the dominant cost while keeping overload and recovery safe.
- [Keep Vue reactivity and component ownership clear](<vue.md>) · `vue` <a id="method-vue"></a>
  Review Vue behavior on the web platform. Add TypeScript guidance when the project separately selects TypeScript.
  - Uses · guide, role, stack
  - Read first: [Build web interfaces around browser behaviour](<web.md>).
  - The role extends [Review a change](<review.md>).
  - For this role, follow the specialist reading for the stack on this page.
  - The stack extends [Build web interfaces around browser behaviour](<web.md>).
  - A read-only specialist for this stack uses the guide on this page.
- [Make failures useful to the caller](<error-handling.md>) · `error-handling` <a id="method-error-handling"></a>
  Keep failures distinguishable, recover partial changes, retry safely and stop cancelled work without confusing local cancellation with a remote outcome.
- [Model Java states and dependencies explicitly](<java.md>) · `java` <a id="method-java"></a>
  Write and review Java with explicit domain states, dependencies, transactions and failure handling.
  - Uses · guide, role, stack
  - Read first: [Change code so it fits](<change.md>).
  - The role extends [Review a change](<review.md>).
  - For this role, follow the specialist reading for the stack on this page.
  - A read-only specialist for this stack uses the guide on this page.
- [Trace a security risk to the action it can reach](<security.md>) · `security` <a id="method-security"></a>
  Trace untrusted input to protected data and actions; check permission, secrets, exports, browser output and the actual failure path.
  - Uses · guide, task, role
  - For the task, first read [Review a change](<review.md>).
  - The task can call on the role on this page.
  - The role extends [Review a change](<review.md>).
- [Write Go with clear interfaces and cancellation](<go.md>) · `go` <a id="method-go"></a>
  Write and review Go code using modules.
  - Uses · guide, role, stack
  - Read first: [Change code so it fits](<change.md>).
  - The role extends [Review a change](<review.md>).
  - For this role, follow the specialist reading for the stack on this page.
  - A read-only specialist for this stack uses the guide on this page.
- [Write Python with explicit inputs and cleanup](<python.md>) · `python` <a id="method-python"></a>
  Write and review Python code and its packaging.
  - Uses · guide, role, stack
  - Read first: [Change code so it fits](<change.md>).
  - For the guide, consult [Review a change](<review.md>), [Trace a security risk to the action it can reach](<security.md>) as needed.
  - For the role, consult [Trace a security risk to the action it can reach](<security.md>) as needed.
  - For the stack, consult [Review a change](<review.md>), [Trace a security risk to the action it can reach](<security.md>) as needed.
  - The role extends [Review a change](<review.md>).
  - For this role, follow the specialist reading for the stack on this page.
  - A read-only specialist for this stack uses the guide on this page.
- [Write Rust with clear ownership](<rust.md>) · `rust` <a id="method-rust"></a>
  Write and review Rust with clear ownership, typed failures, deliberate concurrency and checks that reach the required behaviour.
  - Uses · guide, role, stack
  - Read first: [Change code so it fits](<change.md>).
  - The role extends [Review a change](<review.md>).
  - For this role, follow the specialist reading for the stack on this page.
  - A read-only specialist for this stack uses the guide on this page.

## Tasks

- [Check a journey for races and lost changes](<review/journeys.md>) · `review/journeys` <a id="method-review/journeys"></a>
  Trace a person’s or agent’s journey through interrupted replies, staged changes, restored links and competing writes to find races, lost changes or missed permission checks.
  - Read first: [Review a change](<review.md>).
  - The task can call on the role from [Review a change](<review.md>).
- [Check whether the design needs its complexity](<review/complexity.md>) · `review/complexity` <a id="method-review/complexity"></a>
  Check which present requirements justify added layers, concepts and dependencies, and propose simpler ways to keep the required behaviour.
  - Read first: [Review a change](<review.md>).
- [Choose checks that can catch the failure](<testing.md>) · `testing` <a id="method-testing"></a>
  Choose tests that expose the failure, isolate a fault along a pipeline and judge what the results support.
  - Uses · guide (internal), task, role, policy
  - Read first: [Change code so it fits](<change.md>).
  - The task can call on the role on this page.
- [Find and fix the cause of a failed build](<build.md>) · `build` <a id="method-build"></a>
  Check which working copy produced a build before reusing it, or find and correct a build failure within the agreed work.
  - Uses · guide (internal), task, role
  - Read first: [Change code so it fits](<change.md>).
  - For the task, first read [Make failures useful to the caller](<error-handling.md>).
  - The task can call on the role on this page.
- [Find consequential gaps in the tests](<testing/coverage.md>) · `testing/coverage` <a id="method-testing/coverage"></a>
  Use coverage to find consequential gaps and strengthen tests that would catch a regression.
  - Read first: [Choose checks that can catch the failure](<testing.md>).
  - The task can call on the role from [Choose checks that can catch the failure](<testing.md>).
- [Give the next worker enough context to continue](#method-handoff)
- [Improve a measured bottleneck](<performance.md>) · `performance` <a id="method-performance"></a>
  Improve a measured bottleneck by changing one cause and comparing correctness, performance and costs under the same conditions.
  - Uses · guide (internal), task
  - Read first: [Change code so it fits](<change.md>).
  - For the task, first read [Keep responses timely and data fresh](<response-time.md>).
- [Prepare an input without losing what matters](<input-conversion.md>) · `input-conversion` <a id="method-input-conversion"></a>
  Compare an input conversion with its original, preserving the quality, integrity, privacy, fallback and cancellation the task needs.
  - Uses · guide (internal), task
  - Read first: [Change code so it fits](<change.md>).
  - For the task, first read [Make failures useful to the caller](<error-handling.md>).
- [Review a change](<review.md>) · `review` <a id="method-review"></a>
  Review a local change or pull request, establish each finding and explain what the code and checks support.
  - Uses · guide (internal), task, role, policy
  - Read first: [Change code so it fits](<change.md>).
  - The task can call on the role on this page.
- [Run the repository check and read its result](<testing/repository.md>) · `testing/repository` <a id="method-testing/repository"></a>
  Run the project's check, confirm the required stages and assertions ran, and read the result the consumer receives.
  - Read first: [Choose checks that can catch the failure](<testing.md>), [Establish what actually ran](<execution.md>).
- [Simplify code while keeping its behaviour](<refactor.md>) · `refactor` <a id="method-refactor"></a>
  Simplify code after tracing its callers, keeping the behaviour and compatibility they need.
  - Read first: [Change code so it fits](<change.md>).
  - Read as needed: [Choose the simplest complete solution](<change/choice.md>), [Review a change](<review.md>).
- [Trace a security risk to the action it can reach](#method-security)

## Roles

- [Change code so it fits](#method-change)
- [Check TypeScript types against runtime data](#method-typescript)
- [Check Zola templates, content and generated pages](#method-zola)
- [Choose checks that can catch the failure](#method-testing)
- [Find and fix the cause of a failed build](#method-build)
- [Give React state, effects and async work clear owners](#method-react)
- [Keep C++ ownership and lifetimes explicit](#method-cpp)
- [Keep Vue reactivity and component ownership clear](#method-vue)
- [Model Java states and dependencies explicitly](#method-java)
- [Review a change](#method-review)
- [Trace a security risk to the action it can reach](#method-security)
- [Write Go with clear interfaces and cancellation](#method-go)
- [Write Python with explicit inputs and cleanup](#method-python)
- [Write Rust with clear ownership](#method-rust)

## Stacks and tools

- [Build web interfaces around browser behaviour](#method-web)
- [Check JPA queries, transactions and managed state](#method-spring-data-jpa)
- [Check PyTorch training, evaluation and recovery](#method-pytorch)
- [Check state-machine transitions, completion and recovery](#method-spring-statemachine)
- [Check the Spring service that actually runs](#method-spring)
- [Check TypeScript types against runtime data](#method-typescript)
- [Check Zola templates, content and generated pages](#method-zola)
- [Give React state, effects and async work clear owners](#method-react)
- [Keep C++ ownership and lifetimes explicit](#method-cpp)
- [Keep Vue reactivity and component ownership clear](#method-vue)
- [Model Java states and dependencies explicitly](#method-java)
- [repository-verifier](<repository-verifier.toml>) · `repository-verifier` <a id="method-repository-verifier"></a>
  Run the repository’s chosen check and report its result and limits.
  - Uses · tool recipe
- [Write Go with clear interfaces and cancellation](#method-go)
- [Write Python with explicit inputs and cleanup](#method-python)
- [Write Rust with clear ownership](#method-rust)

## Policies and other resources

- [Change code so it fits](#method-change)
- [Choose checks that can catch the failure](#method-testing)
- [Choose the simplest complete solution](<change/choice.md>) · `change/choice` <a id="method-change/choice"></a>
  After understanding the change and its guarantees, check what is necessary, reuse suitable code and platform facilities, and choose a complete solution that people can maintain.
  - Uses · policy
  - Read first: [Change code so it fits](<change.md>).
- [governing-order](<governing-order.toml>) · `governing-order` <a id="method-governing-order"></a>
  - Uses · governing order
- [Keep the guarantees the change must respect](<change/constraints.md>) · `change/constraints` <a id="method-change/constraints"></a>
  Keep correctness, security, accessibility, input validation, recovery and requested behaviour intact while simplifying. Check who owns the affected data and decisions, and how the consuming system enforces those limits.
  - Uses · policy
  - Read first: [Change code so it fits](<change.md>).
- [Make unfinished work and accepted limits explicit](<change/limits.md>) · `change/limits` <a id="method-change/limits"></a>
  Put unfinished work and accepted limits on the owning work list, with the responsible owner, checks and an observable reason to revisit them.
  - Uses · policy
  - Read first: [Change code so it fits](<change.md>).
- [Review a change](#method-review)
- [Understand the change and what depends on it](<change/impact.md>) · `change/impact` <a id="method-change/impact"></a>
  Trace the current behaviour from its entry to its result, find the cause or the right place for a new capability, and check which users and guarantees the change affects before choosing a solution.
  - Uses · policy
  - Read first: [Change code so it fits](<change.md>).
- [verification-policy](<verification-policy.toml>) · `verification-policy` <a id="method-verification-policy"></a>
  - Uses · capability policy
