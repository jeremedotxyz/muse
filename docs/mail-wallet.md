# muse mail and the wallet

## muse mail: the agent's own inbox

announced at connect 2026 (september 23, 2026): "muse gets its own email address: muse will have its own email address that it can use to get things done, or even just as another way for you to communicate with it."

the address uses the **@muse.ai** domain and belongs to the agent, not to you. setting it up does not give muse access to your gmail or outlook — that's a separate connection ([connectors](connectors.md)). setup starts by asking muse in chat to set up an email, and you verify your own email with a code so muse recognizes messages from you.

rollout dates (secondary only): november 10, 2026 for paid subscribers in the us and canada, widened november 20, 2026 to everyone in supported markets including free plans. those dates could not be verified from a primary source in this pass. the meta help center article "about muse email addresses" — covering handle permanence, verified-address rules, sending limits, and deletion behavior — was referenced in secondary guides but could not be opened directly. the feature itself is primary-verified; the details are not.

what it's for: muse uses its own address to get things done — rsvps, bookings, threads where the agent needs to be the sender — and as another way for you to communicate with it. forward mail to muse and it can act on it.

## wallet and purchases: how muse spends your money

### stripe link: the launch payment method

"when it comes time to pay, muse can checkout with link built by stripe, and it is the first ai agent covered by link's purchase protections: free coverage for damaged or lost items, price drops, no-fee returns, and a return guarantee on eligible purchases. link's wallet for agents generates a one-time-use card so your real card details stay hidden."

stripe's version (september 8, 2026): "at more than 1 million businesses that accept link, muse can check out instantly using a us consumer's preferred payment method saved in link. for other businesses, link issues muse a single-use virtual card scoped to the approved purchase. for every purchase, consumers are asked to approve the transaction total directly in the chat interface, and muse never sees their underlying payment details."

### shop pay and paypal: announced, live status unverified

at launch, shop pay was "coming soon as another way to pay." at connect (september 23, 2026), meta listed "shop pay and paypal for payments" among new connectors. whether either checkout is live in muse as of december 6, 2026 could not be verified from a primary source. 1password support was also "coming soon" at launch, "so muse can use logins a person already has."

### the rules that protect you

- muse checks with you before sensitive actions like sending an email or making a purchase. muse shows a complete audit trail of everything it has done and plans to do.
- muse has no visibility into people's passwords or payment methods.
- purchases always need approval. the user is responsible for transactions muse makes on their behalf.
- connector tools are classified read / write / sensitive write. sensitive writes require approval every use.

### a worked purchase, step by step

1. you tell muse what you want. "buy the black one, size large, under $50."
2. muse finds it — shopping connectors, the web, your saved content — and comes back with the total.
3. you approve the transaction total directly in the chat interface. this is the step that matters: nothing spends without it.
4. link checks out. at a business that accepts link, it uses your saved payment method. elsewhere, link issues a single-use virtual card scoped to the approved purchase. muse never sees your underlying payment details.
5. link's purchase protections cover the order: free coverage for damaged or lost items, price drops, no-fee returns, a return guarantee on eligible purchases.
6. the audit trail records the whole thing. what was bought, for how much, when, with which protections.

the model is: muse proposes, you approve, stripe pays, the protections cover it. the agent never holds your card.

### promotions

no officially stated cashback or promotion was found in any primary source. a secondary report mentions a $25-back offer on a first eligible purchase over $100 via link or shop pay; it could not be verified from meta or stripe. don't quote it as fact.

---

*back to [the guide](../README.md).*
