# Check local knowledge and repair its links

Use `tools/vault.py` to inspect Markdown pages and local Cargo links, find links into a page, repair references after a move, or apply reviewed subject tags. Supply the folders and conventions for this workspace explicitly. The tool does not infer a publication boundary from a Git remote, move files or decide which material to delete. Check the exact reader’s route before treating a working link as evidence for a claim.

Run it from the Pale repository with Python 3.11 or later. Put shared options before the command:

```sh
python3 tools/vault.py --root /absolute/knowledge \
  --root /absolute/repositories --vault /absolute/knowledge --json check
```

## Select the readers and the material they can use

Each `--root` adds a complete search tree. Declare its roles separately. A folder’s name alone cannot say where its readers will see it.

| Option | What the check does |
| --- | --- |
| `--vault DIR` | Follow private pages from their owning README and check the route back, aliases and tags. A link from a living page into temporary work is an error. |
| `--working-area DIR` | Keep broken links in drafts visible for review. Read errors and material left past an explicit task end still fail the check. |
| `--public-root DIR` | Require local repository links to stay in that tree. A repository path is a filesystem reference. |
| `--site-root DIR` | Apply the same publication boundary. Treat a leading slash as a site route. Repeat for every source in the publication. |
| `--template PAGE` | Check links in this exact template. Its generated pages supply their own navigation. |
| `--evidence PAGE=SHA256` | Check a retained source against a trusted lowercase digest. A broken link still fails. |
| `--review-policy FILE` | Use the vault owner’s versioned declarations for every check, preview and repair. |
| `--protect PATH` | Leave the source and its original links alone. Records and Sources have this protection by default. Add a folder name with `--original-name NAME`. |

A publication still gets boundary checks inside a protected tree. Incoming links to protected material remain discoverable. None of these options grants permission to write. Only ordinary unprotected material inside an explicit `--writable` tree is eligible for repair.

A snapshot can still contain the correct words and point to a missing file. Use the recorded origin to resolve a relative link, then check the destination against its own evidence. A later revision can help explain what changed. Record what is still missing with the owner. Never use a new hash of the page under investigation as evidence of its earlier contents.

The site check includes local drafts, `.md`, `.markdown` and landing YAML in any letter case. It leaves notebooks to the publisher. Write a site or identity selector inside labelled double brackets. A selector in an ordinary Markdown link is an error. An explicit heading ID replaces the automatic anchor. Check complex heading attributes and generated anchors in the actual output.

For a routed site the helper reads identities in TOML `[content]` metadata and simple landing YAML content blocks, recognises labelled `[[id:content:guide#section|Guide]]` and `[[site:example.org/path/|Page]]` links, and reports missing or ambiguous identities. The helper checks Markdown in simple inline and indented `body` fields of `.landing.yml` and `.landing.yaml` files. It reads simple component headings and flags a source heading it cannot find. The site compiler decides how each field renders. For a generated identity, supply `--generated-id ID=SOURCE` only after the publisher confirms which source it expands. Each route still needs the publisher’s check. Confirm who publishes it and follow the emitted link to the intended page and anchor in each output. A missing output remains unverified. A draft outside the publication needs a separate source check.

## Keep an earlier account readable

Suppose a study includes a kit as it was distributed. Introduce the kit from a reachable page outside it and explain how to find the material inside. Keep the supplied pages intact. A Markdown reference definition gives the address. Only a use of that definition gives the reader a way in. Point `--review-policy` at a TOML file at the vault root. Replace the revision below with the full local commit ID that contains the checked originals.

```toml
version = 1

[[material]]
role = "collection"
revision = "<full commit ID>"
entry = "Docs/Kit/README.md"
paths = ["Docs/Kit/"]
```

Each policy file can include other declarations with `include = ["Study/review.toml"]` at the top. Paths stay below the declaring file. A trailing slash selects descendants and a single `*` matches one path component. Only tracked `.md` pages at the named revision qualify. A missing or changed page fails and a new neighbour gets the usual checks. Each page has one role.

- A `collection` includes its own README and the pages beneath it. The check reports absent return links and individual routes inside the kit for review. Losing the outside introduction fails.
- A `record` keeps its original ending. An `input` keeps the format its consumer reads. Both still need an introduction. A `restricted` page can stay unlisted. An incoming link fails even from a working draft.
- A `snapshot` preserves earlier words outside the living navigation and alias checks. Ordinary snapshot links still get checked. A sealed original receives a byte check only.

For a record or snapshot the owner can identify known missing destinations with `missing`. First inspect the unclassified findings against the earlier evidence. For the selected group, `vault_policy.missing_digest(rows, directory)` takes its original `missing-target` findings and the directory containing the declaration. It fingerprints each source, line, column and destination including repeats. Only that exact set becomes recovery questions. A change in either direction requires fresh review. Never refresh a fingerprint merely to clear the check.

For a local file outside Git, a `[[guard]]` table takes `file` and the recorded `sha256`. It checks a regular file with mode `0600` and keeps its text out of reader reports. Verify independent recovery by restoring the material separately.

## Choose the command

| Task | Command | Result |
| --- | --- | --- |
| Find broken references and page inconsistencies | `check` | Findings with paths, lines and reasons; no writes |
| Find which files link into a page or local path | `incoming PAGE` | Source paths, line numbers and link destinations; no writes |
| Repair links after a file or folder has moved | `relink OLD NEW` | A list of files that would change; `--apply` applies the newly computed plan |
| Reconcile topic queries and reviewed subjects | `tags` | Proposed graph changes and subject questions; `--apply` writes permitted changes |
| Measure selected build directories | `builds` | A native Pale measurement for every supplied build root; no page scan or cleanup |

Without `--json`, findings and proposed changes print as readable lines. JSON output separates `findings` and `changes`; `builds` also includes the measurements. Exit status `0` means no error finding, though questions marked for review may remain. Status `1` means at least one error finding. Invalid inputs or a failed operation return `2` with an explanation on standard error. Read the findings before treating an exit status as a decision about the content.

## What changed for the reader?

Run the full check with `--json` before editing. Keep the output private. It includes referring passages and file paths. With the same roots, policy and checker, add `--against BEFORE.json` after `check` on the second run. Use `check --summary` for a shorter display. The report keeps the current result in `raw_exit` and the comparison result in `comparison_exit`. Either failure makes the command fail. The summary lists new and unverified errors first, then groups unchanged referring passages by destination. The JSON retains individual occurrences. For retained pages, links to them and earlier findings from incomparable scans, follow the location in the authorised source. Their passages stay out of both reports.

A broken link moved down a paragraph persists. Changing its destination from one missing page to another resolves one failure and introduces another. Two links on one line have separate columns. Alias findings pair the name and each competing page. A different rule version, changed policy, incomplete reader data or coverage lost to a symlink leaves unmatched findings unverified. The checksum detects accidental changes to the report. Keep both reports with the owner who can verify their origin.

Suppose you follow a study to see who took part. The heading survives an edit and the eligibility criteria disappear. The link still opens. The comparison’s `reread` rows show the earlier and current referring passages for changed Markdown destinations linked from scanned private and repository pages, including links out to publication sources. Check the earlier evidence against the current passage and decide whether the claim still holds. The digest covers the whole destination page. The reader decides what the change means.

## Find links into a page

Supply the page's exact path and every tree whose incoming links you need:

```sh
python3 tools/vault.py --root /absolute/knowledge \
  --root /absolute/repositories --json \
  incoming /absolute/knowledge/Project/README.md
```

The list includes unused reference definitions so a later move can still repair their addresses. The destination must be inside a selected root, but it need not exist: a former path can reveal links still needing repair. Matching uses the complete local path, ignoring query strings and heading fragments. The command omits links from the destination to itself and skips the same symlinks and generated directories as the ordinary scan. It does not follow remote URLs or interpret publication IDs or wiki links.

Each result gives the source `path`, one-based `line`, original link `target`, link `kind` and whether the source is `protected`. A reference-style Markdown link points to the line defining its destination, not every use of that definition. HTML links and local Cargo path declarations use the existing parsers. Original records and explicitly protected sources can appear in the result; the command never changes them or any other file and requires no writable root.

JSON places the results in `incoming` and the selected destination in `target`. It keeps read failures in `findings` alongside successful matches and returns status `1` for an incomplete scan. An empty result without read failures means no matching parsed links were found in the selected trees. It says nothing about folders outside that selection or link forms the parser does not support.

## Inspect before changing

`check` reports missing targets and headings, undefined Markdown references and selected publication-boundary violations. An exact heading name in a private link can differ from its portable anchor. The helper reports that case for review in the intended readers. Private-page checks include metadata, aliases, subject and topic tags, navigation from the owning README and links into temporary work. A folder or matching subject name can suggest a review; it cannot settle who owns a page.

Git history may suggest a destination for a missing link. Review that candidate against the actual move; the tool never applies it automatically. Use `check --no-move-suggestions` when you want findings without the history search. `--task-end PATH=YYYY-MM-DD` supplies an actual end date for temporary work; file age does not establish that the task ended. `--hook FILE` names an agent hook configuration to read, and each `--retired-command NAME` names an executable those hooks must no longer call; a hook line that still calls one is reported as a `retired-hook` finding.

The scan reports symlinks without following them. It skips common generated directories, including `.git`, `node_modules`, `target`, `build` and `dist`. Files over the tool's text limit or unreadable files produce findings. A clean result covers only the selected trees and implemented checks; whether an argument is complete or a private fact may be published is outside what it checks.

## Repair a completed move

Move the material through the owner's approved process first. `OLD` must be absent, `NEW` must exist, and both must be within the search roots. The former and current locations and every file needing a repair must be writable and unprotected. Moving a directory cannot remove the protection of a retained page inside it. A protected incoming reference blocks the whole write. Before applying, the tool checks the inventory, sources and loaded policy files again, along with the identity and modification time of each rewritten destination, including assets and directories.

```sh
python3 tools/vault.py --root /absolute/knowledge \
  --writable /absolute/knowledge \
  relink /absolute/knowledge/Old.md /absolute/knowledge/New.md
```

Review the affected files, then repeat the command with `--apply` when those changes are authorised. The command repairs incoming references and relative links inside the moved material. It preserves query strings and heading fragments; run `check` afterward to find a fragment that no longer exists.

Each invocation computes its plan from current files. The CLI preview lists affected files rather than displaying or saving an exact diff. Before applying, the tool checks its inputs again and refuses protected or changed files. Replacements are atomic per file, not across the whole operation: a later write failure can leave earlier files changed. Read the reported completed paths and the repository diff before retrying.

## Apply a reviewed subject or graph query

Supply `--topic-standard` with the workspace's Markdown standard containing one `Root` / `Topics` table. Repeat `--graph` for the Obsidian graph settings to reconcile. The tool changes recognised topic queries while preserving colours and custom filters. An absent or empty palette needs correction. A `problem` row lists comma-separated problem names. Up to two such tags may accompany the subject and two topics. Their order survives a subject repair and they never determine the topic colour. It does not choose a page's subject from its physical folder.

```sh
python3 tools/vault.py --root /absolute/knowledge \
  --vault /absolute/knowledge --writable /absolute/knowledge \
  --topic-standard /absolute/knowledge/Standard.md \
  --graph /absolute/knowledge/.obsidian/graph.json \
  tags --subject /absolute/knowledge/Project/README.md=project
```

`--subject PAGE=TAG` supplies a reviewed subject choice. It can deliberately retain a subject that differs from the containing folder. Other subject questions remain for review. Inspect the proposal before adding `--apply`; the same write protections and partial-failure limits as link repair apply.

## Measure build directories

The `builds` command delegates to an explicitly selected native Pale executable. It reports logical regular-file bytes, not reclaimable disk space. See [Measure build directories](doctor.md#measure-build-directories) for the command, ceilings, incomplete results and symlink rules. The same measurement options can accompany `check`. No command deletes build output.
