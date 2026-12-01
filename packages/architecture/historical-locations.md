+++
description = "Find the original version after its old path or URL has moved or been reused."
uses = [{ scope = "local", resource_id = "historical-records" }]
see_also = [{ scope = "local", resource_id = "recovery/history" }]

[guide]
+++

# Resolve historical bytes after a locator is reused

<a id="check"></a>

An old path or URL can move or be reused, so what it returns today may not be the file a record relied on. Keep the original outcome record and its locator, the path or URL it named. To find that file, use a recovery mapping the owner has approved. It leads from the record, the role the artifact played and its expected content hash (digest) to a saved file, object revision or archive member. Several records may share a locator yet require different bytes. Follow the route as a reader would and verify the original digest. Check every referenced artifact needed by the claim, including nested references in scope.

Test two historical versions at the same former locator, plus a moved or missing saved copy. Swap in the current view and the other record's version as wrong answers the check must catch. A reachable path or plausible title establishes navigation, not historical identity. If the required artifact is not in the copies you are allowed to read, say it is missing and keep the original record for follow-up.

## Before handing off

- [ ] Resolve the locator from the historical record.
- [ ] Test a locator that now returns a different revision.
- [ ] Verify the original bytes before accepting the recovered record.
