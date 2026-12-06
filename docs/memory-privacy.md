# memory and privacy

## what it stores

per meta's help center: interactions (messages, instructions, responses, information from connectors/devices — text, voice, photos, things you create together, information about you or others); information from connectors and devices (emails, calendar events); goals; artifacts; system files (files you upload or create); reminders and scheduled tasks; memories; soul; identity.

## the three editable files

- **memory.md** — information you share, saved so muse can personalize responses. tap the assistant icon, then identity, then memory. edit and delete information in the file directly.
- **soul.md** — who your muse is, including core truths, boundaries, and personality. same path.
- **identity.md** — information about your muse: its name, creature, vibe, tagline. same path.

these are real files, in the vm, editable by you. change the name, change the vibe, change the boundaries — the agent changes with them.

## a worked example: what memory actually does

meta's canonical example is the dinner party. you save a recipe reel on instagram. weeks later you tell muse you're hosting dinner. muse turns the reel into a grocery list, suggests a menu, and remembers your friends' dietary restrictions before it sends the invites — restrictions you mentioned once, in passing, three weeks ago.

that's the whole pitch: it isn't a notebook you fill in. it's the agent noticing what mattered, keeping it, and using it without being asked. the failure mode is the same mechanism in reverse — something you said once, in a context you've forgotten, shaping a decision you didn't expect. that's why the files are editable and why the forget skill exists.

## forgetting

ask muse to forget a topic or a set of interactions. the forget skill looks for information about that person, topic, or matter in its memories and supporting files and removes it "to the best of its ability." you can find out what muse remembers about you at any time by asking directly, or by viewing files like your memory.md.

two honest catches, both from meta's own help pages:

1. **after you delete something from muse, muse may still remember information it learned from what you deleted.** deletion removes the record, not necessarily the lesson.
2. **reset is total and permanent.** settings → data controls → reset muse permanently deletes all information including chat history, files, and active tasks. it cannot be undone.

## training: the toggle that matters

"if you use muse with a secure virtual machine (vm), you decide whether we can use your interactions with muse to train and improve our ai models. this setting is on when you first use muse. you can change it at any time." it's in settings under data controls, and switching it off also applies to earlier interactions and covers connector data and messages muse sends for you. if left on, meta strips names, email addresses, phone numbers, and social security numbers, and separates interactions from the account.

later this year — meta's words, from september — comes the **muse confidential vm**, where the whole vm, including your data and conversations, is encrypted with a key only you hold, so not even meta can access it. on a confidential vm, interactions will not be used to develop and improve ai at meta. as of december 6, 2026, no primary source confirms the confidential vm has shipped.

## privacy, in one paragraph

muse doesn't share your conversations or the data in your vm with meta's ad systems. people can change access or disconnect a service whenever they want. people can also opt out of their interactions being used to train meta's ai models. the full privacy policy is hosted on muse.ai; its effective date is november 16, 2026, with supplemental terms effective november 17, 2026. no retention period is stated in the policy or help pages. meta staff can still reach data when needed to run the service.

## the safety stack

1. **approvals.** muse asks permission before certain actions — sending messages, making purchases, sharing information with a connected app. allow once, always allow, or deny.
2. **the sentinel.** a separate agent, kept apart from muse at the system level. muse proposes actions; only the sentinel can grant permission to perform them. nothing muse does reaches the internet unless the sentinel approves it.
3. **the audit trail.** "muse shows people a complete audit trail of everything it has done and plans to do."
4. **the off switch.** disconnect any connector whenever you want. delete stored data. ask muse to forget a topic. reset muse entirely.

meta's promises, in its own words: "muse doesn't share a person's conversations or the data in their vm with meta's ad systems." "muse is built with automated protections, agentic ai security standards, and user controls designed to prevent harmful content and unauthorized actions." "nothing publishes, sends, or spends without your approval."

the fine print: muse's browsing appears as your activity, so a shop muse visits may later show you an ad — not because muse shared your data with the ad system, but because the shop saw a visit. and "muse can and will still make mistakes." the sentinel is the backstop, not a guarantee.

---

*back to [the guide](../README.md).*
