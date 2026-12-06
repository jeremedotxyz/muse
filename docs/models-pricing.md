# models and pricing

## the model family

muse spark is the first model family from meta superintelligence labs, announced **april 8, 2026**. natively multimodal reasoning — text, image, video, audio in — with tool use, visual chain of thought, and multi-agent orchestration. it replaced llama inside meta ai.

| model | what it is | released | api price per 1m tokens (in / cached / out) | where you get it |
| --- | --- | --- | --- | --- |
| **muse spark 1.3** | the workhorse. powers the muse agent. 1m-token context | sep 2, 2026 | $1.25 / $0.15 / $4.25 | meta model api, muse code, the muse app |
| **muse spark 1.2 / 1.1** | earlier spark versions | jul 9, 2026 (1.1) | same $1.25 / $0.15 / $4.25 | meta model api |
| **muse spark contributor** | same spark, 92% cheaper — in exchange meta may train on your prompts, files, and outputs. rate limit drops from 3,000 to 150 requests/min | — | $0.10 / $0.002 / $0.20 | meta model api only |
| **muse ember 1.0** | smallest hosted model. high-volume cheap steps | nov 9, 2026 | $0.10 / — / $0.50 up to 200k input; $0.30 / $0.012 / $1.50 above 200k | meta model api, muse code |
| **muse wonder 1.0** | the frontier model. long-horizon agent work, active memory, active focus. 1m-token context | oct 12, 2026 | $4.00 / $0.20 / $20.00 | meta model api, muse code; muse app rollout to subscribers first |
| **muse wonder full** | the stronger wonder. no token price at all | oct 12, 2026 | n/a — subscription only | muse code power ($50/mo) and maximum ($200/mo) only. not on the api |
| **muse spark open** | open-weight spark. 816b parameters total, 42b active | oct 15, 2026 | your hardware | hugging face, muse model license |
| **muse glimmer** | small local model | — | — | on-device |

### wonder: active memory and active focus

- **active memory** — carries what matters across conversations and retrieves it when relevant.
- **active focus** — keeps working through failures, tries alternate approaches, and checks in before important actions.

meta positions wonder for multi-hour agent runs, multi-file changes in real repositories, sub-agent orchestration, computer use, insurance claims, lease review, building apps. on artificial analysis' intelligence index (v4.3, around october 12, 2026), wonder full scored 56, wonder 52, spark 1.3 scored 48 — with claude opus 5.5 at 58.

### the contributor mode trade

spark has a **contributor** variant at $0.10 in / $0.20 out — a 92% cut on input — and the price is your data. meta may use your prompts, code, files, and model responses to train future models. muse code subscriptions default to contributor mode. you can turn it off. wonder has no contributor variant at any price.

### the meta model api

served from `https://api.meta.ai/v1`. three request formats — responses, chat completions, and messages — so both the openai and anthropic sdks work after a base-url swap. web search grounding costs $2.50 per 1,000 queries on top of tokens. standard rate limits: 3,000 requests/min, 4,000,000 tokens/min per team. no long-context premium on wonder or spark. ember is the exception: prompts over 200k input tokens reprice the whole request at triple.

## the muse app: free, power, maximum

| plan | price | weekly muse tokens | phone calls | what changes |
| --- | --- | --- | --- | --- |
| **free** | $0 | a usage limit meta does not publish | — | try it, use it now and then |
| **power** | $20/month | 500 million | 10/day | more usage, same features |
| **maximum** | $100/month | 3 billion | 20/day | more usage, same features |

status of these numbers: the $20 and $100 prices were stated at launch and are corroborated by meta's help center via multiple secondary sources. the 500m / 3b weekly token figures and the 10 / 20 daily call allowances are consistently attributed to meta's help center "about muse subscriptions" page, but that page could not be opened directly in this research pass — treat the token figures as secondary-corroborated, not primary-verified. the free tier's numeric cap is unpublished. there is no annual plan and no annual price anywhere. all published plans are monthly, renewable, cancellable anytime. 18+, supported country, meta account.

wonder in the app: meta says it "will soon power experiences in muse, and will roll out first to subscribers." as of december 6, 2026, no primary source confirms it live in the app.

### which plan

- **free** if you use muse now and then. you'll find the limit by hitting it.
- **power ($20/mo)** if you hit the free limit more than once a month. 500m tokens a week is a lot of agent work.
- **maximum ($100/mo)** if you run muse all day, every day, or burn through power's allowance. same features, 6× the tokens. the only reason to pay $100 is volume.

## muse code

| plan | price | what you get |
| --- | --- | --- |
| everyday usage | $5/month | 10–50 prompts every 5 hours; ember, spark, wonder, muse image |
| high usage | $15/month | 5× everyday usage |
| power usage | $50/month | 20× everyday usage + wonder full |
| maximum usage | $200/month | 80× everyday usage + wonder full |

subscriptions default to contributor mode. you can turn it off.

## the meter trap

the app and the api are billed separately. a $100 maximum subscription buys zero api calls. the api and the app are different checkouts, different meters, different bills. know which meter you're on before you build a loop.

---

*back to [the guide](../README.md).*
