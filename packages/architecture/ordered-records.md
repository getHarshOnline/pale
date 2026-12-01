+++
description = "Rebuild a container from its original ordered members and serializer settings."
uses = [{ scope = "local", resource_id = "historical-records" }]
see_also = [{ scope = "local", resource_id = "recovery/containers" }]

[guide]
+++

# Rebuild a serialized container in its original order

<a id="check"></a>

Identify the original container's record, expected hash and byte count, saved carrier and selected members. Fix member order and the rule that turns each selector into a member, such as a numbered entry in a hash-pinned archive. State whether order was captured originally or recovered later. Preserve original keys and their mappings separately from paths opened by the recovery tool. Refuse missing, duplicate or ambiguous selections; legitimate repeated members in the original sequence still retain their separate positions.

Fix the serializer and byte-affecting options: encoding, escaping, indentation, separators, newline conversion and final newline. Identical members or parsed values can produce different bytes. Replay original order rather than current filesystem traversal. Containers with different membership or serialisation need distinct records.

Rehearse in isolation and compare hash and byte count with the original. If only the hash is needed and reading is permitted, stream the output straight into the hash calculation. Keep any required inspection copy where its owner permits. Test changed order, serializer options and missing members. Contents that mean the same but hash differently leave exact recovery unproved. The owner decides retention, use and disclosure.

## Before handing off

- [ ] Read the original member sequence and serialized form.
- [ ] Rebuild and verify in that order, including duplicates.
- [ ] Check the actual bytes when the reader relies on byte identity.
