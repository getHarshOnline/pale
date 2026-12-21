+++
description = "Check a restore against the minimum state the owner recorded independently of the backup, including permissions revoked since the backup."
uses = [{ scope = "local", resource_id = "verified-input" }]
see_also = [{ scope = "local", resource_id = "recovery/acceptance" }]

[guide]
+++

# Check who may use the recovered state

<a id="check"></a>

Restoring old state can revive expired grants, consumed requests, deleted records or earlier policies. Keep the minimum permitted state outside the failure and restore domain it protects, as the anchor you compare restored state with. Test whether backup, whole-machine restore or cloning can roll back that anchor together with the data. A copy restored along with the data cannot serve as an independent anchor. Identify the exact permission state and checkpoint as well as its ordered position. Timestamps do not repair rollback.

Compare restored state with that independent anchor:

| Observation | Recovery action |
| --- | --- |
| The exact accepted state and the anchor agree | Continue the owning system's readiness checks. |
| State is ahead by the verified pending successor, or by a permitted unbroken chain of successors | Finish only the external marker advance that is still outstanding, and keep the original identity and outcome record. |
| State is behind, equal coordinates identify different bytes, or a predecessor is missing | Refuse use and retain observations for authorised recovery. |
| A required anchor is absent or cannot be authenticated | Block dependent effects and follow the owner's recovery policy. Starting again needs separate permission and evidence. |

If the protocol advances an external marker after a database commit, interrupt on both sides of that step. Inspect committed state before resuming. Confirm that an uncertain response cannot cause another mutation, outcome record or repeated external effect. Test stale backup, equal coordinate with changed digest and clean restoration at the expected position. Report accepted and refused ranges, rehearsal results and the production decision still needed.

## Before handing off

- [ ] Read the owner and permission state that recovery would keep.
- [ ] Test that older or superseded permissions cannot return.
- [ ] Check who can approve the recovered state before using it.
