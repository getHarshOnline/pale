# Pale

Every coding tool asks for permissions and context. When you work across repositories, companies and clients, the same rules follow you into every session. Pale lets you write them once in a workspace. It resolves who is involved, what belongs to whom, how the work connects and what each participant may do. Today its local tools answer what applies to a repository, what a proposed change would affect and which guidance files it would generate.

Pale supplies the language and compiler. Your workspace is the program. Pale is a meta harness. Its design coordinates Weave, Scope, Counsel, RawFish and Gazette through the tools you already use. RawFish and Gazette also run on their own. Weave is designed to work independently. Through Weave’s planned read interface, Scope would be able to read permitted records with or without Pale. The next step is to connect Claude Code and Codex hooks to Pale’s resident service on your machine and show that the hosts enforce its answers. The same design can coordinate people’s identities, access and work without agents.

Pale holds the declared world steady during a run and checks proposed changes before a new version takes over. What happens in a run can inform later changes. Evaluating a change, adopting it and releasing it in the product that owns it are separate steps.

Pale calls its append-only history of references genealogy. It shows where work came from, what it relied on and what followed. The records themselves stay with their owners, so the next person or agent can pick up the work without a retelling. The resident components have tests for recording these links. The next link is Scope’s write-back: Scope would save the context it gave an agent and Pale would record a pointer to it. That would let Reckon, Causality’s evaluation laboratory, study what the agent was given, what it did and what followed.

Pale 0.0.1 is unreleased. Build it from source. Harsh Joshi is its author and originator. RawThoughts Enterprises Private Limited owns the product and distribution.

## What you can try now

The local tools compile Pale Workspace declarations and Packages, inspect the resulting configuration, compare a proposed change and prepare repository guidance. A Package pairs a reusable Markdown method with a typed TOML declaration. A Pack carries facts or policy attested by its issuer. Your workspace chooses the methods for a duty and pins the exact releases it uses. The planned standard library would tell a method which product supplies a capability in each mode. The command line, agents, editors and language SDKs use the same Rust application behavior.

Start with [Getting started](docs/getting-started.md) to build the CLI and try a built-in computation that normalizes a path list without reading or changing files. Then use the [workspace example](docs/workspace.md#try-a-complete-portable-workspace) to compile declarations, or the [repository-guidance starter](docs/examples/guidance-workspace/README.md) to review and install selected instructions for Codex or Claude Code while preserving the repository's own instructions. The [Package library](packages/README.md) holds the reusable methods.

The local tools work before resident activation, under the permissions of the host and project. The ordinary executables neither discover nor start a resident. The CLI can send a hook event over an explicitly configured connection, which still blocks native work. The tested resident components and embedded connections are described below.

## Keep each system responsible for its work

Pale is for configuration and coordination rules that need to work across several tools. The resident path, whose components are tested but not yet joined into a running service, checks the route and permissions, carries work to its owner and connects the reported result to the request. For example, configuration review distinguishes an operation with no binding from a bound operation that lacks a required provider; both findings describe the configuration alone, and a running provider or a completed external action is a separate fact.

A native owner that already meets the need can be used directly. Whatever holds a chat, a task, a source index, a memory, a model or a publication stays the owner of it: connected applications retain their data, identities, permissions and records of completed work, and Pale coordinates their use without replacing any of them.

## One implementation behind the interfaces

The Rust engine crates own compilation, application rules and resident behavior. SDKs and interfaces expose those operations; adapters perform I/O, and integrations connect the supported host interfaces.

Pale v0.0.1 stays in one modular repository, without Git submodules. The root Cargo workspace builds the inward engine and adapters; SDKs, interfaces and integrations retain independent manifests and build commands. The [source layout](docs/source-layout.md) maps their homes and dependency rules.

The main client paths lead inward to the shared behavior. Each arrow means “uses”:

```mermaid
flowchart TD
    Integrations["Native integrations"] -->|host-supported route| Clients
    subgraph Clients["Interfaces and language SDKs"]
        MCP["pale-mcp"] --> CLI["pale-cli"]
        Protocols["LSP, ACP and A2A"]
        Languages["Language SDKs"]
    end
    CLI --> SDK["pale-sdk"]
    Protocols --> SDK
    Languages --> SDK
    Integrations -->|directly, from Rust| SDK
    SDK --> Application["pale-application"]
    Application --> Core["Core, kernel, contracts and ports"]
```

Native integrations use only the route their host supports: an interface, a language SDK or, for a Rust component, pale-sdk directly. They do not provide another path to Pale internals.

Each interface has a defined job:

- pale-cli has one internal Pale dependency: pale-sdk.
- pale-mcp calls the CLI's command dispatcher in the same process, so its tools run the same commands without parsing terminal output or rebuilding application behavior.
- pale-lsp provides compiler-backed Pale Workspace authoring support through the editor-safe part of pale-sdk. It is not a general language server for repositories on which agents happen to work.
- pale-acp conducts one caller-supplied stable-v1 coding-agent connection. It owns no agent loop, transcript, filesystem authority, or native effect.
- pale-a2a can inspect one canonical `Delegate` handle without a resident. With a caller-provisioned authenticated `ResidentAttachment`, it can also start, advance, observe, and cancel a `Delegate` through the resident-owned operation service. Like the ordinary executables, it finds no resident by itself; production signing, anti-rollback storage and a deployment-qualified HTTPS carrier belong to the integration work described below.
- Go and Python expose the operations registered as eligible for each of them, which Go lists through `Capabilities()` and Python through `capability_ids`; complete parity with the Rust API is the work in front. Node and capability-confined WASM deliberately expose smaller sets. Unsupported operations remain explicit, and every shared operation retains one semantic owner.
- Native integrations translate host identities, permissions, events, effects, and read-back through the appropriate interface or SDK. They do not copy compiler, diagnostic, graph, or provider semantics.

## Connect to a resident from an embedding application

The source contains resident-state, recovery, provider-dispatch, consultation and A2A components with focused tests. The generated [bundle identity](contracts/conformance/cross-leaf.v1/bundle-identity.json) identifies the portable contract set used by these surfaces.

The Rust SDK exposes resident operations through a caller-supplied, authenticated `ResidentAttachment`. Embedded CLI, MCP and A2A paths can use it. The calling application provides the connection and response checks. Production signing, anti-rollback storage, installation and deployment-qualified external effects still require their own integration and qualification.

## Private configuration stays outside the reusable distribution

Pale ships no person's settings. Your own workspace, kept in a separate repository, chooses the Packages, declares your projects, execution workspaces and repositories, and binds them to your machines and providers. Compiling that configuration does not start a resident or cause any outside effect.

## Licence and credits

Pale's implementation and Package corpus use [AGPL-3.0-or-later](LICENSE). Generated contracts and thin language bindings use [Apache-2.0](contracts/LICENSE), as identified by their manifests. The binding's licence does not change the licence of the engine it links or embeds. Third-party material keeps its own terms and required notices.

Pale's Packages began from [ECC at `591ab5c`](https://github.com/affaan-m/ECC/tree/591ab5cbd3f2f65860ea91c226e410b1502c8e2e) and [ponytail at `16f2980`](https://github.com/DietrichGebert/ponytail/tree/16f29800fd2681bdf24f3eb4ccffe38be3baec6b), both MIT. We rewrote most of it; [NOTICE](NOTICE) gives the counts. [Package notices](packages/NOTICE) credit the other adapted methods and preserve their terms, and [THIRD_PARTY_LICENSES](THIRD_PARTY_LICENSES) keeps the retained upstream licence texts. The release job generates the dependency inventory for each artifact it ships; none is committed here, and an inventory of the source does not establish what a binary contains.

Commercial use is permitted under the applicable licence. Alternative terms require a separate written agreement with RawThoughts Enterprises Private Limited; this repository grants none. See [NOTICE](NOTICE) for ownership, [CITATION.cff](CITATION.cff) for citation and [CONTRIBUTING.md](CONTRIBUTING.md) for contribution requirements. Outside contributions remain closed pending review of the [draft agreement](CLA.md) and a way to record acceptance.
