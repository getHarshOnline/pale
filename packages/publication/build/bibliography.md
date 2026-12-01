# Check the bibliography in the rendered document

Identify the master document, bibliography inputs and processor. Begin with clean auxiliary state or invalidate stale bibliography output. Use fresh auxiliary files and diagnostics to determine whether entries were requested, including explicit inclusion without an in-text citation. Accept an empty bibliography only when the document is allowed to have none and the diagnostics show only the expected messages for an empty one.

Check status and diagnostics together: a processor can report success with a missing key, and an earlier PDF can remain after a later failure. Count that PDF as the earlier build's output and leave it out of this run's results. For a cited document, check resolution of required keys and the expected reference text in the final artifact. For a citation-free document, check for stale entries or an empty reference heading.

Test five cases: a valid citation, a master document with no citations, a missing database or style, an unresolved key, and a rerun over stale bibliography output. In the build result, report each stage and what you read in the final file separately from typography, visual review and the publisher's acceptance.

## Worked example

Build a cited document with clean auxiliary files. Remove a required database key and rerun while the earlier PDF remains. Check diagnostics, restore the key, rebuild and read the rendered references. Also build a citation-free document and verify that earlier entries and an empty heading are absent.
