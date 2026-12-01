+++
description = "Check that archive installation or asset selection uses the bytes actually reviewed and accepted."

[guide]
+++

# Keep the reviewed asset through storage and selection

Use this guide when an archive is installed or the selected asset changes, to check that the bytes going out are the ones that were reviewed and accepted. Editorial meaning and wording have their own review.

Associate the review, render record, observations and any owner acceptance with the candidate's result record. Before installing the archive or issuing its record, compare copied review and evidence with those identities. Compare each against the accepted record, since two mutable files could agree after both were replaced. When checking an older result, compare its acceptance with the content hash (the digest) named in the original review, and keep the acceptance to what that review covered.

Before changing the selection index, check that the installed media and the owner's acceptance record, read from where they now sit, match exactly what was approved for that selection. Test three failures: a file swapped between review and copying, a file replaced after staging, and a record that changes during promotion. If anything does not match, keep the previous selection and use the system's recovery route to check the media and the index. If a rollback did not complete, say so in the result and keep what shows it. Archive integrity and selection do not grant release permission; the owning system supplies schema, commit and recovery.

## Before handing off

- [ ] Does the installed asset match the reviewed version?
- [ ] Were the actual destination and changed renditions checked?
- [ ] Is it clear who can decide to replace the asset?
