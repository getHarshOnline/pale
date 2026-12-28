+++
description = "Use coverage to find consequential gaps and strengthen tests that would catch a regression."

[task]
roles = [{ scope = "local", resource_id = "testing" }]
outputs = ["In the reply: prioritised gaps, tests run, remaining unprotected behaviour and why the review is finished."]
+++

# Find consequential gaps in the tests

Use the project's coverage report to locate code that may lack a useful test. Apply [the testing method](../testing.md) to judge assertions and failure cases, then prioritise gaps by consequence, reachability and regression value. For each proposed test, say what result would fail if the behaviour were wrong.

Compare the covered count and eligible denominator within the same scope. Removing unexercised code or changing inclusion rules can raise a percentage without testing new behaviour; report that separately and check any removal through its caller. Rank a trivial uncovered line below a covered branch whose assertions miss a serious error.

Compare the paths the request named with those the change actually introduced, bypassed or retired. A near miss can identify a missing case even when a person caught the error before delivery. Would the test have caught it without them?

Add or strengthen only meaningful tests within the task's scope. Do not weaken a threshold or add assertions that merely repeat the implementation to improve the number. In the reply, give the prioritised gaps, tests run, remaining unprotected behaviour and why the review is finished.
