# apps and the browser

## the apps

| surface | how to get it | notes |
| --- | --- | --- |
| **ios / ipad** | app store, "muse from meta", free with in-app purchases, seller meta platforms, inc. | requires ios/ipados 18.0 or later. ~4.8–4.9 stars |
| **android** | google play, "muse from meta", free with in-app purchases | package `com.facebook.aura`, 10m+ downloads, ~4.8 stars. updated nov 24, 2026 |
| **mac** | downloaded directly from meta at ai.meta.com/muse/download — **not** the mac app store | organizes files, fills out forms, pulls from messages, calendar and notes, with permission. computer use included |
| **web** | muse.ai | the full version, same meta account sign-in |
| **whatsapp** | message muse directly in whatsapp | a channel, not a connector |
| **chrome extension** | chrome web store, "muse from meta" | side panel, browses with *your* chrome (below) |
| **windows** | — | no native windows app as of december 6, 2026. use muse.ai in a browser |

same agent everywhere: same memory, same goals, same connectors. the mac app additionally reaches local files, messages, calendar, and notes with permission.

## the chrome extension

the extension puts muse in chrome's side panel so you can chat from any page. the important part is whose browser it uses: **yours**. muse browses using your personal chrome — your own signed-in sessions — instead of meta's remote browser. its tabs open in their own tab group and muse can only act in those tabs. requires chrome 137 or later, opens with alt+shift+c. to get it, ask muse in chat to download the chrome extension, then sign in.

what it can't see: your saved passwords, your browsing history, or your chrome settings. passwords on a webpage are stripped from the text before muse reads it. because it uses your chrome, muse can use any website you're already logged into without asking for your login details again.

announced by alexandr wang on x on november 20, 2026 — 200,000 people already using it. first spotted on the chrome web store around november 13, 2026. whether it requires a paid plan is not stated by meta; secondary reporting says shopping, travel bookings, and phone calls via the extension are for paid subscribers in the us.

## the secure vm browser

muse's cloud computer has a full browser. open it yourself from the chat — a viewing window that shows what muse is doing — and take control to pause it, or stop the task entirely. per meta's help center, it's for: booking appointments, making purchases on your behalf, filling out online forms, and keeping an eye on things like price drops.

logins work through a **secure credentials store**. credentials go into secure storage, so muse can use them without seeing them. muse has no visibility into people's passwords or payment methods, and it cannot see passwords a person types into the browser themselves. when muse browses on your behalf, it may accept essential cookies on third-party websites. you can ask muse in chat about its browsing — "show all urls you have visited in the last week" — and it will tell you.

approvals: muse asks you to confirm before certain important actions in the browser, like making a purchase. change what requires approval by default in permissions under settings. meta's line: "you're responsible for overseeing what muse does in the browser."

## what to watch for

- **check the urls.** the audit trail is the feature — use it.
- **cookies are accepted for you.** muse may accept essential cookies on third-party sites while browsing on your behalf.
- **take control is a real button.** open browser → take control pauses muse mid-task. use it the moment something looks wrong.
- **the chrome extension is safer for logged-in sites.** your browser, your sessions, muse only in its own tab group.

no primary page mentions captchas, bot checks, or sites that block muse's browser. amazon blocking muse is press reporting only, not a meta statement. when a site won't let muse in, expect silence, not an error with a plan.

---

*back to [the guide](../README.md).*
