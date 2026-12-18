# Pale

Every coding tool asks for permissions and context. Pale gives the tools you already use a common workspace to read from. The SDK, command line, editor and agent interfaces share one Rust implementation for resolving how people, projects, repositories and systems relate. An integration can ask what configuration applies to a duty and what a proposed edit would change. Packages add reusable roles and procedures. Pale is a meta harness, designed to coordinate Weave, Scope, Counsel, RawFish and Gazette through the tools you already use. RawFish and Gazette also run independently. The local tools answer workspace questions today. The next step is to connect Claude Code and Codex hooks to Pale’s resident service to ask what work may run and what context it needs.

## Start with your integration

::::card-group

:::card

[Build the command-line tool](getting-started.md)

Build from source and run a computation on supplied data.

:::

:::card

[Embed the compiler](sdks.md)

Choose a language binding and compile a workspace from your own application.

:::

:::card

[Connect an editor or agent](interfaces.md)

Find the protocol that fits your host and check what the caller supplies.

:::

::::

To inspect a workspace or install review instructions in a repository, start with the [product guides](https://rawthoughts.in/pale/).

## What can run locally {#understand-the-boundaries}

The local tools compile and inspect workspaces and compare proposed changes. You can preview the guidance generated from Package roles and policies before writing it to a repository. The starter’s review instructions cover making, testing and reviewing a change. See [Working with a workspace](workspace.md) for the inputs and comparisons, and [Package authoring](package-authoring.md) for how to compose guidance from a single source.

A complete resident deployment needs an authenticated connection, configured trust and a managed lifecycle. The compiled configuration describes the connections. The applications themselves control access and must be started separately. [Pale architecture](architecture.md) follows a change from compilation to a repository update.
