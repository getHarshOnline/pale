+++
description = "Review a shop\u2019s launch rehearsal through purchase, fulfilment, cancellation, return and refund."

[task]
outputs = ["In the review: evidence for each customer journey and responsible owner.", "Launch blockers and the sales and availability claims supported by the checks."]
+++

# Review a shop's launch rehearsal

Identify the seller, storefront version, commerce account, environment, selected product variants and intended customers. For each handoff, name its owner and the system where its result can be read back. Keep the catalogue, sellable stock, order, payment, fulfilment, notification, return and refund states separate. Read the applicable support requirements and policies from their owners.

Compare what the storefront shows and sends to checkout with the product variant, price and availability in the system that owns them. Review an authorised order rehearsal through fulfilment and any promised return and refund. Review a separate cancellation before fulfilment. Match each outcome to its originating order and read back what happened to the payment, the stock and the fulfilment separately. A return can be recorded before its refund settles; cancellation may need a different way to undo its effects.

Include two faults in the rehearsal: a storefront showing a stale variant, and an apparent success while a downstream change is missing. Check whether the evidence detects both. Keep a missing, delayed or mismatched downstream result open even when the customer received a confirmation. Say which parts of the rehearsal ran against a fixture and which ran in the actual launch environment, and name who can settle each open question.

In the review, give the evidence for each customer journey and responsible owner, remaining launch blockers, and which sales and availability claims are supported. This task reviews evidence. Creating orders, moving money, publishing claims and approving launch require their own permissions.

## Before handing off

- [ ] Has the intended storefront's purchase path been inspected?
- [ ] Do the product, terms and transaction checks cover the planned launch?
- [ ] Are unresolved obligations and the go-live decision with their owners?
