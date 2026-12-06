# how it works

## anatomy of a task

what actually happens when you say "book me a table for two on friday at 7pm somewhere good in portland":

1. **the main agent plans.** it reads your message, your memory (dietary restrictions? favorite neighborhood? budget?), and your connectors (opentable, calendar, gmail).
2. **subagents fan out.** one checks opentable availability. one checks your calendar for conflicts. one pulls your past restaurant picks from memory. they run in parallel and report back.
3. **the main agent decides and asks.** it comes back with options, or with a booking ready to confirm. a purchase or a reservation — anything with money or a commitment attached — stops for your approval.
4. **the sentinel approves the internet access.** every outward step runs through the sentinel. muse proposes; the sentinel permits.
5. **the audit trail records it.** what it did, what it plans to do, what skills it used. tap the assistant icon to see it.

a chatbot would have given you a list of restaurants. muse gives you a table.

## subagents

spark 1.1 was trained for it: as the main agent it gathers context, makes a plan, and delegates execution across parallel subagents; as a subagent it sticks to its job, understands its tools, and escalates back to the main agent when it needs to. the muse agent you talk to is the main agent. the work you don't see — the research, the checks, the parallel sweeps — is subagents doing their jobs and reporting back.

no primary source states a numeric depth limit for delegation or a maximum number of parallel subagents.

## skills

skills are built-in capabilities that let muse perform specific tasks. meta's help center: "think of them as specialised tools that your muse can use. things such as creating podcasts, generating images, compiling research, drafting documents, creating dashboards or browsing the web." when you give muse a request, it determines which skills are needed and gets to work. skills are developed by meta, automatically available, and you don't need to install them separately.

examples meta gives: "create a podcast about world war i" uses audio generation + web browsing. "create a pdf comparing coffee beans" uses document creation. "generate an image of a cat playing piano" uses image generation.

two different things share the name "skills":

- **muse skills** (this product): built-in, automatic, no install. discover them through the ideas tab, by asking "what can you help me with?", or by trying a digest, a podcast, an image, a pdf, or research.
- **muse code skills** (the developer coding agent): a `SKILL.md` file. a completely different mechanism for a completely different product.

you can review what skills were used in your activity log — tap the assistant icon.

## tools and connectors

muse figures out which built-in skills it needs and gets to work. it can browse the web, pull information from connected apps, and take action across multiple steps. connector tools are classified read / write / sensitive write. reads and writes from platform connectors default to **ask on first use**; you can choose always-allow for tools that aren't sensitive. sensitive writes require approval **every use**.

and if a task needs a tool that doesn't exist, your agent builds it for you. that's meta's claim, on the muse.ai homepage.

## scheduled work

muse can set reminders, track goals, and monitor things you care about, working in the background on your behalf. ask it to monitor daily weather reports and alert you about rain, and it does that on its own without you checking in. reminders and scheduled tasks are stored so they can be delivered on schedule; view them by tapping the assistant icon, then upcoming; ask muse in chat to update or delete a reminder or scheduled task.

what's **not** documented: the words "cron" and "hook" appear nowhere in meta's primary docs for muse. there's no published recurrence syntax, no scheduling limits page, no event-driven automation doc. the product clearly does scheduled and proactive work — the mechanisms exist — but meta documents them only as "ask in chat" and "it monitors things."

## proactive work

muse "proactively helps with people's goals and suggests ideas." it "remembers what matters to a person, so it can make suggestions unprompted and act on details that person only mentioned once." the canonical example: it can turn a recipe reel you saved on instagram into a grocery list, suggest a menu for your dinner party, and remember your friends' dietary restrictions before it sends the invites. goals get check-ins. the ideas tab surfaces personalised task suggestions. how proactive work is scheduled, batched, or tuned is not documented anywhere primary — see [verification](verification.md).

---

*back to [the guide](../README.md).*
