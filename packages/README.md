# Pale Packages

A **Package** gives people and agents a method they can use across projects. Take a payment review. The method tells you how to check who can approve a payment. A **Pack** carries facts or policy attested by its issuer, such as the limits of that person’s authority. The payment application keeps the record of what happened.

A workspace selects the methods for a duty and pins the exact releases of the Packages and Packs it uses. Each release identifies its exact contents. In the planned standard library a method could name a capability and find the product that supplies it in the selected mode, the matching manual and a way to proceed if the capability is absent.

You can read the methods directly today. Delivering the right method to a working agent through its compiled profile, hooks and MCP server is the next step. Start with the project’s instructions, evidence, tools and criteria for success. Which decision do you need help with?

## Choose by task

| If you need to… | Start here |
| --- | --- |
| Make or review a code change, diagnose a failure, or run a repository check | [Engineering](engineering/INDEX.md) |
| Find who can decide or act, and what a tool is allowed to do | [Governance](governance/INDEX.md) |
| Choose a Git workflow, or design a contract, data model, service, recovery path or release | [Architecture](architecture/INDEX.md) |
| Write agent instructions, pass work to a specialist, or review a workflow | [Agent Work](agent-work/INDEX.md) |
| Build and compare workflows, handle retries, or bring in human review | [Automation](automation/INDEX.md) |
| Choose examples, trace a result, or find why a check stopped telling the truth | [Evaluation](evaluation/INDEX.md) |
| Plan research, work in notebooks, or judge what a source supports | [Research](research/INDEX.md) |
| Compare models, check numerical results, or estimate runtime cost | [Model Work](model-work/INDEX.md) |
| Choose a design direction, build an interface, or check how it looks and feels | [Design](design/INDEX.md) |
| Shape an article or guide, prepare a publication, or check a local render | [Publication](publication/INDEX.md) |
| Turn a user need into a capability and decide what to build first | [Product](product/INDEX.md) |
| Assess a business decision, operating plan or launch | [Business](business/INDEX.md) |
| Review a risk, control or claim before relying on it | [Assurance](assurance/INDEX.md) |
| Frame a money question, project what fails first, or close an owner's books for review | [Finance](finance/INDEX.md) |

**Has the question changed?** When a queue empties, [account for the work due](evaluation/rows.md). If a rehearsal could have hidden a real job, [check the next run](automation/check.md). When the scope grows, [measure progress](product/progress.md) and ask [who is relying on the earlier figure](business/engagement.md).

## Use the pages directly

**Did you arrive at a particular paragraph?** Keep your place. Find the page in its family’s `INDEX.md` by title or by its path within the family without `.md`. A link can take you straight past something you need to read first.

```mermaid
flowchart TD
    A["A paragraph or a task"] --> B["Find the page in its family index"]
    B --> C{"What are you here to do?"}
    C -->|Understand delegation| D["Read the guide and its prerequisites"]
    C -->|Hand over the work| E["Include what the next person needs"]
    D --> F["Return to the question"]
    E --> F
    F -->|A new decision arises| B
```

Suppose you open [Split work and brief the people doing it](agent-work/delegate.md). Are you trying to understand the method or about to give somebody the work? In the second case the [entry for delegation](agent-work/INDEX.md#method-delegate) also asks you to read [what the next person needs to continue](engineering/handoff.md). Check the brief against what that person actually received.

Look for **Read first** and any instruction for your use, such as **For the task, first read**. An entry may have only the second. Open each required guide with its own prerequisites, including the parent the index names. Read a shared guide once. If another route also lists it as optional, the requirement still stands. **Read as needed** offers another line of enquiry. If a finding changes the decision, follow that lead and bring the answer back to the passage you started from.

Taking a role? Check its parent roles and the specialist guides for the stacks in use. A task can offer a specialist without calling one. A supporting guide marked internal can help you understand a method without being selectable on its own. If an old link leads to a page absent from the index, check the source and release that govern the work before relying on it.

For example, when fixing a page transition, start with the project's design references and motion tokens. Use Design to decide what should move and how the transition should respond to a second input. Open the guide for the library already in the project if you need its API. Check the transition in the rendered interface. For a Gazette build, use Publication to decide which render and checks you need, then use Gazette to run them. The publisher decides whether the result can go live.

For repository work, use Engineering's verification method and the repository's own check command. For local automation exports, use the [shared n8n and Appsmith tools](../tools/automation-verification/README.md). The project supplies the inputs and decides what differences are acceptable.

## Use the declarations in Pale

The family’s `package.toml` and page headers supply the reading relationships for the index, the [catalogue preview](../docs/package-authoring.md#read-composition-as-part-of-the-contract) and the compiler. The workspace supplies tool bindings. The project’s configuration and tools tell you what actually runs. Project facts, design assets, credentials and operating state stay with their owners.

To install repository guidance before resident activation, use the [repository-guidance example](../docs/examples/guidance-workspace/README.md). To change a family, start with [Package authoring](../docs/package-authoring.md). Edit the source and its declarations together, then regenerate the index. See [source bundles](../docs/package-source-bundles.md) for copying a family and its licences to another checkout.

Engineering's review method adapts the finding checks and false-positive examples from [ECC](https://github.com/affaan-m/ECC/blob/591ab5cbd3f2f65860ea91c226e410b1502c8e2e/agents/code-reviewer.md). Source credits and their terms travel in [NOTICE](NOTICE).

Engineering, Agent Work, Architecture and Automation adapt practices from [tstack](https://github.com/t3dotgg/tstack/tree/11e37a74d0a6868c121cd0910ab2b3bd9873b92a); their source terms are in [NOTICE](NOTICE). The adaptations use the consumer's providers, permissions and repository rules:

| Upstream skill | Home in Pale and adaptation |
| --- | --- |
| `council` | [Review](engineering/review.md) carries independent review across the consumer's selected providers, findings and disagreements. It does not mandate three providers or numerical scores. |
| `sol-loop` | [Review](engineering/review.md) carries a fixed candidate, bounded rounds and follow-up on changed behaviour and unresolved findings. The consumer selects the reviewer; a missing required provider remains an open review. |
| `takeover` | [Handoff](engineering/handoff.md) and [repository strategy](architecture/repo/strategy.md) recover intent, current work and contributors' credit before continuing. They do not require a replacement PR when an in-place continuation fits. |
| `modernize` | [Repository strategy](architecture/repo/strategy.md) reassesses whether the change still belongs, then compares and checks the updated series. Rebasing, pushing and closing retain their own permissions. |
| `file-pr` | [Repository strategy](architecture/repo/strategy.md) checks for an existing request and leads its description with the problem and resulting behaviour. Draft status and attribution follow the repository. |
| `leaving-pr-comments` | [Review comments](architecture/repo/strategy.md#write-a-review-comment-that-answers-the-finding) answer the finding, preview the proposed post, use verified attribution and read back the result. No fixed bot label is imposed. |
| `babysit-pr` | [Repository strategy](architecture/repo/strategy.md) and [agent operation](agent-work/operate.md) use one observer through checks, reviews and the agreed outcome. They retain unresolved older findings and use the repository's actual review requirements, not a fixed bot list or bundled watcher. |
| `full-send` | [Unattended work](agent-work/unattended.md) and [workflow completion](automation/workflow.md) carry authorised work through its observed result. The phrase itself grants no push, merge, test or deployment permission. |
| `full-stop` | [Unattended work](agent-work/unattended.md) and [repository strategy](architecture/repo/strategy.md) stop at the agreed handoff and check for automatic merging. Ordinary emphasis does not select a workflow or change permission. |
