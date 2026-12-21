# Architecture

Package ID: `pale.architecture` · [Manifest](package.toml)

Decide which system owns a change, what its callers rely on and how to release or recover it safely.

Find the title or path without `.md`. Read the shared guides and those for your use. An internal guide supports another entry. A workspace selects exported uses.

## Guides

- [Check a record transformation](<transform.md>) · `transform` <a id="method-transform"></a>
  Check record meaning, keys, incremental coverage and every write or delivery a pipeline performs.
  - Uses · guide, task
  - For the task, first read [Check what an analysis counts](<../evaluation/rows.md>).
- [Check a release's contents and source records](<release-materials.md>) · `release-materials` <a id="method-release-materials"></a>
  Compare release contents with source records, licence notices and required source delivery.
  - Uses · guide, task
- [Check commands that may be retried](<retry.md>) · `retry` <a id="method-retry"></a>
  Test command retries, saved outcomes, concurrent writes and lease takeover without duplicating effects.
- [Check deletion and its dependent copies](<erase.md>) · `erase` <a id="method-erase"></a>
  Check deletion across copies, dependent views and backups without reviving removed data.
  - Uses · guide, task
  - For the task, first read [Plan and check a restore](<restore.md>).
- [Check identity and permissions across a binding](<identity.md>) · `identity` <a id="method-identity"></a>
  Check identity mappings, current permissions, role reassignment and revocation.
  - Read as needed: [Keep contract identity and permissions intact](<contracts/identities.md>).
- [Check recovered historical records](<historical-records.md>) · `historical-records` <a id="method-historical-records"></a>
  Recover the original historical bytes and check rights to keep and use them separately.
  - Read first: [Consume the exact bytes you verified](<verified-input.md>).
  - Read as needed: [Verify recovered references from their original base](<historical-links.md>), [Resolve historical bytes after a locator is reused](<historical-locations.md>), [Rebuild a serialized container in its original order](<ordered-records.md>), [Verify a rebuilt archive container](<rebuild-archive.md>), [Recover historical records and their references](<recovery/history.md>), [Verify where restored metadata came from](<restored-metadata.md>), [Prove the replacement route before retiring a recovery copy](<retire-copy.md>), [Preserve each record when storage is shared](<shared-storage.md>).
- [Check snapshot coverage, removals and activation](<import.md>) · `import` <a id="method-import"></a>
  Check snapshot coverage, incomplete legacy records, quiet feeds, permitted removals and the generation consumers see.
  - Uses · guide, task
- [Check the backup and its restore target](<restore-target.md>) · `restore-target` <a id="method-restore-target"></a>
  Check backup reservations, link targets and the actual destination before and after restoration.
  - Read first: [Consume the exact bytes you verified](<verified-input.md>).
  - Read as needed: [Restore the intended backup into the intended target](<recovery/targets.md>).
- [Check the contract version before integration](<contract-version.md>) · `contract-version` <a id="method-contract-version"></a>
  Verify the published schemas and dependencies a consumer pins, including excluded profiles.
  - Read as needed: [Keep contract identity and permissions intact](<contracts/identities.md>).
- [Check Vite inputs and browser output](<vite-build.md>) · `vite-build` <a id="method-vite-build"></a>
  Check Vite build inputs, plugins, browser-visible settings and production output.
  - Uses · guide, stack
  - The stack extends [Build web interfaces around browser behaviour](<../engineering/web.md>).
  - A read-only specialist for this stack uses the guide on this page.
- [Check what an export includes and omits](<export.md>) · `export` <a id="method-export"></a>
  Export only permitted members and metadata, with checked revisions, limits and delivery.
  - Read as needed: [Keep meaning and effects through translation](<contracts/translation.md>).
- [Check which shared definition the consumer loads](<loaded-definitions.md>) · `loaded-definitions` <a id="method-loaded-definitions"></a>
  Identify which definitions the consumer loads, even when different inputs produce equal output.
  - Read as needed: [Check the definition and validation used by a consumer](<contracts/definitions.md>).
- [Check who may use the recovered state](<restored-permissions.md>) · `restored-permissions` <a id="method-restored-permissions"></a>
  Check a restore against the minimum state the owner recorded independently of the backup, including permissions revoked since the backup.
  - Read first: [Consume the exact bytes you verified](<verified-input.md>).
  - Read as needed: [Check the commit and the next recovery path](<recovery/acceptance.md>).
- [Choose a version-control workflow](<git.md>) · `git` <a id="method-git"></a>
  Choose a Git workflow, reassess older changes and follow pull requests through checks and integration.
  - Read as needed: [Check fork lineage and what a recipient can reach](<repo/delivery.md>), [Verify what the staged change contains](<repo/staging.md>), [Choose a Git strategy from the actual repository state](<repo/strategy.md>).
- [Choose how to release, observe and recover](<release.md>) · `release` <a id="method-release"></a>
  Plan release stages, exposure, observation, compatibility and recovery before widening use.
  - Uses · guide, task
  - For the task, first read [Check a release's contents and source records](<release-materials.md>).
  - Read as needed: [Check field-device paths in the environment they use](<release/devices.md>), [Check standalone and integrated operation](<release/integrations.md>), [Check who owns a running process](<release/processes.md>), [Read back the release and check the recovery path](<release/read-back.md>).
- [Choose Redis structures for the state they hold](<redis-storage.md>) · `redis-storage` <a id="method-redis-storage"></a>
  Choose and test Redis caches, leases, counters and event streams for their required guarantees.
  - Uses · guide, stack
  - A read-only specialist for this stack uses the guide on this page.
- [Compare protocols against the same operation](<protocols.md>) · `protocols` <a id="method-protocols"></a>
  Compare discovery, permissions and actual outcomes for one operation across protocols.
  - Read as needed: [Compare actual behaviour across contract profiles](<contracts/profiles.md>).
- [Consume the exact bytes you verified](<verified-input.md>) · `verified-input` <a id="method-verified-input"></a>
  Ensure the reader consumes the bytes it verified, even when paths or nested references change.
- [Design an HTTP interface](<http.md>) · `http` <a id="method-http"></a>
  Design HTTP resources, requests, pagination, errors, access controls and compatible changes.
  - Read as needed: [Evolve a shared contract with its consumers](<contracts.md>), [Verify the meaning preserved across an edge](<meaning.md>).
- [Evolve a shared contract with its consumers](<contracts.md>) · `contracts` <a id="method-contracts"></a>
  Change a shared interface while checking old and new producers, consumers and migration paths.
  - Uses · guide, task
  - For the task, first read [Check commands that may be retried](<retry.md>).
  - Read as needed: [Check the definition and validation used by a consumer](<contracts/definitions.md>), [Keep contract identity and permissions intact](<contracts/identities.md>), [Compare actual behaviour across contract profiles](<contracts/profiles.md>), [Keep meaning and effects through translation](<contracts/translation.md>), [Separate tuning controls from contract changes](<settings.md>).
- [Identify the source a check actually used](<source-state.md>) · `source-state` <a id="method-source-state"></a>
  Identify the source, staged files and local dependencies a build, review or restore actually used.
- [Keep application rules independent of infrastructure](<components.md>) · `components` <a id="method-components"></a>
  Keep application rules independent of adapters and check tenant isolation in storage and retrieval.
- [Keep the reasons for an architecture decision](<decisions.md>) · `decisions` <a id="method-decisions"></a>
  Write down a lasting design decision on the repository’s decisions page: the question, what pushed on it at the time, the real alternatives, the evidence, why this one, what it costs and which earlier decision it replaces.
  - Uses · guide, task
  - For the task, first read [Give the next worker enough context to continue](<../engineering/handoff.md>).
- [Plan and check a restore](<restore.md>) · `restore` <a id="method-restore"></a>
  Check that a restore really works: from a known backup, to a known checkpoint, on the real system.
  - Uses · guide, task
  - Read first: [Consume the exact bytes you verified](<verified-input.md>).
  - Read as needed: [Verify recovered references from their original base](<historical-links.md>), [Check the commit and the next recovery path](<recovery/acceptance.md>), [Rebuild archive containers and shared storage](<recovery/containers.md>), [Recover historical records and their references](<recovery/history.md>), [Restore the intended backup into the intended target](<recovery/targets.md>).
- [Plan changes to stored data](<migrate.md>) · `migrate` <a id="method-migrate"></a>
  Plan schema and data changes around running readers, writers, backfills and recovery.
  - Uses · guide, task
  - For the task, first read [Plan and check a restore](<restore.md>).
  - Read as needed: [Resolve migration history before modifying it](<data/history.md>), [Separate legacy reads from successor writes](<data/old-readers.md>).
- [Preserve each record when storage is shared](<shared-storage.md>) · `shared-storage` <a id="method-shared-storage"></a>
  Share identical bytes while preserving each record’s access, metadata and retention rules.
  - Read first: [Check recovered historical records](<historical-records.md>).
  - Read as needed: [Rebuild archive containers and shared storage](<recovery/containers.md>).
- [Prove the replacement route before retiring a recovery copy](<retire-copy.md>) · `retire-copy` <a id="method-retire-copy"></a>
  Prove that the live state, history and independent backup remain recoverable before retiring a copy.
  - Read first: [Check recovered historical records](<historical-records.md>).
  - Read as needed: [Check the commit and the next recovery path](<recovery/acceptance.md>), [Retire a route only after its replacement passes its own gate](<retire-route.md>).
- [Rebuild a serialized container in its original order](<ordered-records.md>) · `ordered-records` <a id="method-ordered-records"></a>
  Rebuild a container from its original ordered members and serializer settings.
  - Read first: [Check recovered historical records](<historical-records.md>).
  - Read as needed: [Rebuild archive containers and shared storage](<recovery/containers.md>).
- [Resolve historical bytes after a locator is reused](<historical-locations.md>) · `historical-locations` <a id="method-historical-locations"></a>
  Find the original version after its old path or URL has moved or been reused.
  - Read first: [Check recovered historical records](<historical-records.md>).
  - Read as needed: [Recover historical records and their references](<recovery/history.md>).
- [Retire a route only after its replacement passes its own gate](<retire-route.md>) · `retire-route` <a id="method-retire-route"></a>
  Retire an old route only after the domain that replaces it passes its own gate, and account for every route before calling the retirement complete.
  - Read as needed: [Prove the replacement route before retiring a recovery copy](<retire-copy.md>).
- [Review dbt models, hooks and tests](<dbt-models.md>) · `dbt-models` <a id="method-dbt-models"></a>
  Review a dbt model’s actual target, hooks, incremental logic and tests.
  - Uses · guide, task, stack
  - For the task, first read [Check a record transformation](<transform.md>), [Check what an analysis counts](<../evaluation/rows.md>).
  - A read-only specialist for this stack uses the guide on this page.
- [Review PostgreSQL storage and queries](<postgres.md>) · `postgres` <a id="method-postgres"></a>
  Review PostgreSQL queries, constraints, transactions, access controls and migration behaviour.
  - Uses · guide, stack
  - A read-only specialist for this stack uses the guide on this page.
- [Separate terminology from compatibility identifiers](<terminology.md>) · `terminology` <a id="method-terminology"></a>
  Change explanatory names while preserving historical meaning and required wire identifiers.
  - Read as needed: [Keep contract identity and permissions intact](<contracts/identities.md>).
- [Separate tuning controls from contract changes](<settings.md>) · `settings` <a id="method-settings"></a>
  Distinguish permitted tuning from contract changes and test refresh and deadline behaviour.
  - Read as needed: [Compare actual behaviour across contract profiles](<contracts/profiles.md>).
- [Test a checkpoint by restoring its components independently](<restore-components.md>) · `restore-components` <a id="method-restore-components"></a>
  Restore components independently, then check whether their combined checkpoint can return to service.
  - Read first: [Consume the exact bytes you verified](<verified-input.md>).
  - Read as needed: [Restore the intended backup into the intended target](<recovery/targets.md>).
- [Test existing behaviour and the added capability separately](<existing-behaviour.md>) · `existing-behaviour` <a id="method-existing-behaviour"></a>
  Test inherited behaviour and new capabilities separately so neither hides the other’s failures.
  - Read as needed: [Compare actual behaviour across contract profiles](<contracts/profiles.md>).
- [Test strict decoding and interrupted store writes](<store-writes.md>) · `store-writes` <a id="method-store-writes"></a>
  Test full record decoding, reference checks and failure between dependent store writes.
  - Read first: [Consume the exact bytes you verified](<verified-input.md>).
  - Read as needed: [Restore the intended backup into the intended target](<recovery/targets.md>).
- [Understand a codebase for the task at hand](<codebase.md>) · `codebase` <a id="method-codebase"></a>
  Trace a task through real code and verify the source, index, entry points and checks used.
  - Uses · guide, task
  - For the task, first read [Identify the source a check actually used](<source-state.md>), [Give the next worker enough context to continue](<../engineering/handoff.md>).
- [Verify a rebuilt archive container](<rebuild-archive.md>) · `rebuild-archive` <a id="method-rebuild-archive"></a>
  Compare recovered members, archive bytes and distributed containers as separate identities.
  - Read first: [Check recovered historical records](<historical-records.md>).
  - Read as needed: [Rebuild archive containers and shared storage](<recovery/containers.md>).
- [Verify generated contracts at the consumer boundary](<generated-definitions.md>) · `generated-definitions` <a id="method-generated-definitions"></a>
  Check generated contracts against their source and through the consumer that loads them.
  - Read first: [Verify which validation checks ran](<validation.md>).
  - Read as needed: [Check the definition and validation used by a consumer](<contracts/definitions.md>).
- [Verify identity across generated names and locators](<names.md>) · `names` <a id="method-names"></a>
  Check that generated names and addresses resolve to the intended records without collisions.
  - Read as needed: [Keep contract identity and permissions intact](<contracts/identities.md>).
- [Verify recovered references from their original base](<historical-links.md>) · `historical-links` <a id="method-historical-links"></a>
  Resolve recovered links and fragments from the original document’s base and version.
  - Read first: [Check recovered historical records](<historical-records.md>).
  - Read as needed: [Recover historical records and their references](<recovery/history.md>).
- [Verify the exact commit before advancing recovery](<recovery-commit.md>) · `recovery-commit` <a id="method-recovery-commit"></a>
  Verify what actually committed and reconcile lost replies before advancing recovery.
  - Read first: [Consume the exact bytes you verified](<verified-input.md>).
  - Read as needed: [Check the commit and the next recovery path](<recovery/acceptance.md>).
- [Verify the meaning preserved across an edge](<meaning.md>) · `meaning` <a id="method-meaning"></a>
  Test whether consumers preserve meaning across translations and changed contract profiles.
  - Read as needed: [Keep meaning and effects through translation](<contracts/translation.md>).
- [Verify what an intermediary preserves when it writes](<record-writes.md>) · `record-writes` <a id="method-record-writes"></a>
  Check whether a complete read/write path preserves fields, values and seals.
  - Read as needed: [Keep meaning and effects through translation](<contracts/translation.md>).
- [Verify where restored metadata came from](<restored-metadata.md>) · `restored-metadata` <a id="method-restored-metadata"></a>
  Check which restored metadata was captured originally and which the restore introduced.
  - Read first: [Check recovered historical records](<historical-records.md>).
  - Read as needed: [Recover historical records and their references](<recovery/history.md>).
- [Verify which validation checks ran](<validation.md>) · `validation` <a id="method-validation"></a>
  Compare required checks with assertions actually executed and explain changed coverage.
  - Read as needed: [Check the definition and validation used by a consumer](<contracts/definitions.md>).

## Tasks

- [Check a record transformation](#method-transform)
- [Check a release's contents and source records](#method-release-materials)
- [Check deletion and its dependent copies](#method-erase)
- [Check snapshot coverage, removals and activation](#method-import)
- [Choose how to release, observe and recover](#method-release)
- [Evolve a shared contract with its consumers](#method-contracts)
- [Keep the reasons for an architecture decision](#method-decisions)
- [Plan and check a restore](#method-restore)
- [Plan changes to stored data](#method-migrate)
- [Propose an architecture change](<propose-design.md>) · `propose-design` <a id="method-propose-design"></a>
  Compare architecture choices and recommend responsibilities and change order.
  - Read first: [Evolve a shared contract with its consumers](<contracts.md>), [Keep application rules independent of infrastructure](<components.md>).
  - The task can call on the role from [Review an architecture independently](<architecture-review.md>).
- [Review a fork and its consumer](<fork-review.md>) · `fork-review` <a id="method-fork-review"></a>
  Check a fork’s source, refs, transport and the version its consumer actually uses.
  - Read first: [Choose a version-control workflow](<git.md>).
- [Review a live status view](<diagnostics.md>) · `diagnostics` <a id="method-diagnostics"></a>
  Check that a live status view respects permissions, preserves meaning and shows recovery accurately.
  - Read first: [Verify the meaning preserved across an edge](<meaning.md>).
- [Review a PostgreSQL change](<review-postgres.md>) · `review-postgres` <a id="method-review-postgres"></a>
  Review PostgreSQL queries, migrations and access changes using actual database observations.
  - Read first: [Review PostgreSQL storage and queries](<postgres.md>).
  - The task can call on the role from [Review a database change](<database-review.md>).
- [Review dbt models, hooks and tests](#method-dbt-models)
- [Understand a codebase for the task at hand](#method-codebase)

## Roles

- [Review a database change](<database-review.md>) · `database-review` <a id="method-database-review"></a>
  Review a PostgreSQL change using supplied queries, migrations, plans and test results.
  - Read first: [Plan changes to stored data](<migrate.md>).
  - For this role, follow the specialist reading for the stack from [Review PostgreSQL storage and queries](<postgres.md>).
- [Review an architecture independently](<architecture-review.md>) · `architecture-review` <a id="method-architecture-review"></a>
  Independently review an architecture proposal, alternatives, risks and required checks.
  - Read first: [Evolve a shared contract with its consumers](<contracts.md>), [Keep application rules independent of infrastructure](<components.md>).

## Stacks and tools

- [Check Vite inputs and browser output](#method-vite-build)
- [Choose Redis structures for the state they hold](#method-redis-storage)
- [Review dbt models, hooks and tests](#method-dbt-models)
- [Review PostgreSQL storage and queries](#method-postgres)

## Other supporting resources

- [Check field-device paths in the environment they use](<release/devices.md>) · `release/devices` <a id="method-release/devices"></a>
  Use it to identify the device, firmware, site, gateway and consumer revision, and to observe reachability, event capture, buffering and delivery separately.
  - Uses · guide (internal)
  - Read first: [Choose how to release, observe and recover](<release.md>).
- [Check fork lineage and what a recipient can reach](<repo/delivery.md>) · `repo/delivery` <a id="method-repo/delivery"></a>
  Use it to identify the canonical upstream, local mirror, maintained branch and consumer pin separately and to verify ancestry before advancing a mirror.
  - Uses · guide (internal)
  - Read first: [Choose a version-control workflow](<git.md>).
- [Check standalone and integrated operation](<release/integrations.md>) · `release/integrations` <a id="method-release/integrations"></a>
  Use it to check each claimed operating profile, standalone from a clean installation and integrated through a permitted provider binding.
  - Uses · guide (internal)
  - Read first: [Choose how to release, observe and recover](<release.md>).
- [Check the commit and the next recovery path](<recovery/acceptance.md>) · `recovery/acceptance` <a id="method-recovery/acceptance"></a>
  Before accepting recovered state, moving a recovery marker or retiring a copy.
  - Uses · guide (internal)
  - Read first: [Plan and check a restore](<restore.md>).
  - Read as needed: [Verify the exact commit before advancing recovery](<recovery-commit.md>), [Check who may use the recovered state](<restored-permissions.md>), [Prove the replacement route before retiring a recovery copy](<retire-copy.md>).
- [Check the definition and validation used by a consumer](<contracts/definitions.md>) · `contracts/definitions` <a id="method-contracts/definitions"></a>
  Check which validation covers the definitions and generated contracts a consumer actually imports.
  - Uses · guide (internal)
  - Read first: [Evolve a shared contract with its consumers](<contracts.md>).
  - Read as needed: [Verify generated contracts at the consumer boundary](<generated-definitions.md>), [Check which shared definition the consumer loads](<loaded-definitions.md>), [Verify which validation checks ran](<validation.md>).
- [Check who owns a running process](<release/processes.md>) · `release/processes` <a id="method-release/processes"></a>
  Use it before startup or cleanup, to identify the executable, instance, supervisor and process identity before signalling anything.
  - Uses · guide (internal)
  - Read first: [Choose how to release, observe and recover](<release.md>).
- [Choose a Git strategy from the actual repository state](<repo/strategy.md>) · `repo/strategy` <a id="method-repo/strategy"></a>
  Use it before recommending Git commands, to identify the owner, worktree, branch, upstreams, protections and consumers and to keep the decisions separate.
  - Uses · guide (internal)
  - Read first: [Choose a version-control workflow](<git.md>).
- [Compare actual behaviour across contract profiles](<contracts/profiles.md>) · `contracts/profiles` <a id="method-contracts/profiles"></a>
  For protocol adapters, inherited behaviour or operator settings that make one contract behave differently by profile.
  - Uses · guide (internal)
  - Read first: [Evolve a shared contract with its consumers](<contracts.md>).
  - Read as needed: [Test existing behaviour and the added capability separately](<existing-behaviour.md>), [Compare protocols against the same operation](<protocols.md>), [Separate tuning controls from contract changes](<settings.md>).
- [Keep contract identity and permissions intact](<contracts/identities.md>) · `contracts/identities` <a id="method-contracts/identities"></a>
  Check that identity and permissions survive a change of name, location, contract version or binding.
  - Uses · guide (internal)
  - Read first: [Evolve a shared contract with its consumers](<contracts.md>).
  - Read as needed: [Check the contract version before integration](<contract-version.md>), [Check identity and permissions across a binding](<identity.md>), [Verify identity across generated names and locators](<names.md>), [Separate terminology from compatibility identifiers](<terminology.md>).
- [Keep meaning and effects through translation](<contracts/translation.md>) · `contracts/translation` <a id="method-contracts/translation"></a>
  Check that meaning and effects survive when a consumer interprets a contract, a relay rewrites a record or an export selects part of a source.
  - Uses · guide (internal)
  - Read first: [Evolve a shared contract with its consumers](<contracts.md>).
  - Read as needed: [Check what an export includes and omits](<export.md>), [Verify the meaning preserved across an edge](<meaning.md>), [Verify what an intermediary preserves when it writes](<record-writes.md>).
- [Read back the release and check the recovery path](<release/read-back.md>) · `release/read-back` <a id="method-release/read-back"></a>
  Check the served release, compression and delivery at each destination. Choose recovery from the changes that actually committed.
  - Uses · guide (internal)
  - Read first: [Choose how to release, observe and recover](<release.md>).
- [Rebuild archive containers and shared storage](<recovery/containers.md>) · `recovery/containers` <a id="method-recovery/containers"></a>
  When recovering archives, ordered streams or records that share physical storage.
  - Uses · guide (internal)
  - Read first: [Plan and check a restore](<restore.md>).
  - Read as needed: [Rebuild a serialized container in its original order](<ordered-records.md>), [Verify a rebuilt archive container](<rebuild-archive.md>), [Preserve each record when storage is shared](<shared-storage.md>).
- [Recover historical records and their references](<recovery/history.md>) · `recovery/history` <a id="method-recovery/history"></a>
  Use it to find an earlier record and what it actually linked to, and to choose the check for the recovered record, its location, its links or its metadata.
  - Uses · guide (internal)
  - Read first: [Plan and check a restore](<restore.md>).
  - Read as needed: [Verify recovered references from their original base](<historical-links.md>), [Resolve historical bytes after a locator is reused](<historical-locations.md>), [Check recovered historical records](<historical-records.md>), [Verify where restored metadata came from](<restored-metadata.md>).
- [Resolve migration history before modifying it](<data/history.md>) · `data/history` <a id="method-data/history"></a>
  Use it to read the configured includes, execution order and applicable profile, and to compare the migration ledger with the actual database state before changing a migration.
  - Uses · guide (internal)
  - Read first: [Plan changes to stored data](<migrate.md>).
- [Restore the intended backup into the intended target](<recovery/targets.md>) · `recovery/targets` <a id="method-recovery/targets"></a>
  To identify the backup, the restore destination and each component that must be recovered independently.
  - Uses · guide (internal)
  - Read first: [Plan and check a restore](<restore.md>).
  - Read as needed: [Test a checkpoint by restoring its components independently](<restore-components.md>), [Check the backup and its restore target](<restore-target.md>), [Test strict decoding and interrupted store writes](<store-writes.md>).
- [Separate legacy reads from successor writes](<data/old-readers.md>) · `data/old-readers` <a id="method-data/old-readers"></a>
  Use it when an adapter serves old records, to identify the permitted sources and their precedence and to check that reading never backfills, mutates or merges originals.
  - Uses · guide (internal)
  - Read first: [Plan changes to stored data](<migrate.md>).
- [Verify what the staged change contains](<repo/staging.md>) · `repo/staging` <a id="method-repo/staging"></a>
  Use it before staging, to identify the repository root, index, baseline tree and permitted paths and to read machine-readable path records.
  - Uses · guide (internal)
  - Read first: [Choose a version-control workflow](<git.md>).
