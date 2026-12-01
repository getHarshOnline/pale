+++
description = "Review PostgreSQL queries, migrations and access changes using actual database observations."

[task]
uses = [{ scope = "local", resource_id = "postgres" }]
roles = [{ scope = "local", resource_id = "database-review" }]
outputs = ["In the review reply: scope, evidence, findings and recommendation.", "Missing checks and their responsible owners."]
+++

# Review a PostgreSQL change

Identify the query, migration or access change, the role that will execute it, the data model and transaction. Inspect the available execution plan and database test results. Check permissions, locking and constraints separately. Where feasible, use an isolated role or policy that should fail as a negative control.

An execution plan supports conclusions about that query and data; it does not guarantee throughput. In the review reply, give the findings, the evidence still missing and the database checks needed to supply it, including inspection of the stored result. The database owner runs those checks and any writes.

## Before handing off

- [ ] Inspect the actual query, access scope and expected write.
- [ ] Check constraints, locks and the rollback or retry behaviour.
- [ ] Read back the result on the intended database.
