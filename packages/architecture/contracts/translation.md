+++
description = "Check that meaning and effects survive when a consumer interprets a contract, a relay rewrites a record or an export selects part of a source."
uses = [{ scope = "local", resource_id = "contracts" }]

[guide]
exposure = "internal"
+++

# Keep meaning and effects through translation

Use these checks when consumers interpret a contract, intermediaries rewrite records or an export selects part of a source. Keep repeatable checks in the owning system's tests and report results and unresolved mappings in the review.

## Choose the check

- [Verify the meaning preserved across an edge](../meaning.md#check).
- [Verify what an intermediary preserves when it writes](../record-writes.md#check).
- [Check what an export includes and omits](../export.md#check).

## Worked example

An intermediary reads a field it does not expose and writes the record back. Compare source and result to see whether the field, precision and update behaviour survive. If an export supports only a subset, name it and verify excluded data stays out.
