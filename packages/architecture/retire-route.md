+++
description = "Retire an old route only after the domain that replaces it passes its own gate, and account for every route before calling the retirement complete."
see_also = [{ scope = "local", resource_id = "retire-copy" }]

[guide]
+++

# Retire a route only after its replacement passes its own gate

A route is any way a caller reaches a behaviour: an address, an endpoint, a queue, a command, a link, a scheduled job, a mailbox, or the place a copy of data is read from. Retire the old route when the domain that replaces it has passed its own acceptance gate, meaning the checks its owner applies to work that arrives that way, such as authentication, permissions, validation and recovery. The side being retired cannot declare the replacement ready, and a successful request through the new route shows only that this request went through.

## Account for the whole estate before claiming full retirement

List every route to the behaviour, not only the documented ones. Look in configuration, scheduled jobs, other repositories, saved links and bookmarks, partner or customer integrations, and the paths used only at month end, in recovery or in an audit. Compare the list with usage records covering a period long enough to include the rare paths. Give each route one of three outcomes: its replacement and that replacement's gate result, the owner's decision to drop it, or a named gap.

A route without an outcome blocks the word "retired". Say which routes are retired and which remain, with the owner of each remaining one. Routes that sit in someone else's domain, such as a partner's integration, need that owner's confirmation of the move and not only the absence of recent traffic.

## Move callers, then turn the route off

Before the shadow period, agree how much coverage is needed, which differences block the move, who may authorise it and when to turn back. Compare both routes on the same inputs, including failures, retries and cases the old route handled quietly. Only the old route may act. Check that it can resume after a switch without repeating effects the replacement has committed.

Once the replacement passes those checks and the person responsible authorises the switch, move callers across. Compare remaining use with the forecast and account for every caller. When the old route closes, make it refuse with a pointer to its replacement. Keep the way back through a full cycle of the replacement’s work. Remove the old route and configuration when authorised. The same care applies to a copy of data, covered by [retiring a recovery copy](retire-copy.md).

For example, a service moves from one address to a new gateway. The gateway passes its own authentication and permission checks. The usage log shows a weekly job and a partner still calling the old address. Check the job’s next run on the new gateway and obtain the partner’s confirmation. Once all callers have moved, refuse the old address with a pointer to the gateway. A full cycle later, its owner can authorise removal.

## Before handing off

- [ ] Has the replacement passed its owner's gate for the work arriving by this route?
- [ ] Does every route in the estate have a replacement, a drop decision or a named gap?
- [ ] Can the retirement be reversed until the replacement has served a full cycle?
