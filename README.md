# muse

**meta's personal ai agent, fully mapped — the useful parts, the weird parts, and the bill.**

muse is not one thing. it is an agent with its own cloud computer, a model family, a coding agent, a browser that is also your browser, a memory that edits like a file, a voice, a space builder, an email address, a wallet, and a $299 device that talks. this guide covers all of them — what each one is, how to use it, what it costs, and where it breaks.

**status: working guide, version 0.1.0.** researched and verified against live sources on **december 6, 2026**. every price, limit, and model name below traces to a source in the [verification record](docs/verification.md). where the docs are thin, contradictory, or silent, it says so instead of guessing. muse moves fast and meta renames things constantly — re-check the docs before you bet money on any number here.

## run a check in two minutes

```bash
git clone https://github.com/jeremedotxyz/muse.git
cd muse
python3 -m pip install requests
PYTHONPATH=src python3 -m muse_guide.sitecheck
```

that checks muse's public pages are alive — no key needed. to call the model behind muse, get a key at [dev.meta.ai](https://dev.meta.ai) and run the ask recipe:

```bash
export META_API_KEY="..."
PYTHONPATH=src python3 -m muse_guide.ask "explain why the sky is blue in one sentence"
```

full setup, models, and the rest of the api surface are in [the models and pricing doc](docs/models-pricing.md).

## the map

| piece | what it is | where it lives | what it costs | who it's for |
| --- | --- | --- | --- | --- |
| **muse (the agent)** | personal ai agent. you tell it what you want done, it does it across your apps and the web, asks before anything irreversible | ios, android, mac, web (muse.ai), whatsapp | free with a usage limit; power $20/mo, maximum $100/mo | anyone who wants tasks done, not answers |
| **muse spark** | the model family that powers the agent. spark 1.3 is the workhorse | inside the agent, plus the meta model api | app: plan usage. api: $1.25 in / $4.25 out per 1m tokens | everyone using muse, plus developers |
| **muse wonder** | the frontier model. bigger, slower, better at long multi-step work | meta model api, muse code; rolling out to muse subscribers first | api: $4 in / $20 out per 1m tokens | developers and paid subscribers |
| **muse code** | the coding agent. terminal agent built on the same models | your terminal | $5–$200/mo | developers writing code with an agent |
| **muse charm** | the first device made just for muse. press the button, talk, done | your pocket | $299 + verizon 5g after the first free year | people who want muse without their phone |
| **muse mail** | muse's own email address (@muse.ai) it uses to get things done | inside muse | included | anyone who wants muse to handle email threads |

two things that will save you confusion later:

1. **muse the agent and muse the model family are different things.** muse spark is the brain; muse is the product that uses it. muse wonder is a stronger brain that does not yet run the app you use every day — as of december 6, 2026, meta says it rolls out to subscribers first, and nobody has confirmed it live in the app.
2. **the $20 and $100 plans buy the same features.** power and maximum differ only in how many tokens you get per week. there is no feature gate between them — no wonder access, no extra connectors, just more usage.

---

## first workflow

1. pick the piece you want from the map above.
2. if it is the agent, just open the app — no setup beyond a meta account. if it is the api, get a key at [dev.meta.ai](https://dev.meta.ai).
3. run [recipe 6](docs/recipes.md) — the site checker — to prove the public pages are alive.
4. read the doc for the piece you actually want: [how it works](docs/how-it-works.md), [memory and privacy](docs/memory-privacy.md), or [spaces](docs/spaces.md).
5. check [models and pricing](docs/models-pricing.md) before you build anything that runs on a loop — the app and the api are billed separately, and ember's 200k cliff is where the money goes.
6. when something surprises you, check [gotchas](docs/gotchas.md) first. it is probably already in there.

## documentation

| Document | Contents |
|---|---|
| [what muse is](docs/what-is-muse.md) | the agent, the map, where it is, the timeline |
| [models and pricing](docs/models-pricing.md) | spark, wonder, ember, contributor mode, the model api, app plans, muse code, which plan |
| [apps and the browser](docs/apps-browser.md) | ios, android, mac, web, whatsapp, chrome extension, the secure vm browser |
| [how it works](docs/how-it-works.md) | anatomy of a task, subagents, skills, tools, scheduled work, proactive work |
| [memory and privacy](docs/memory-privacy.md) | what it stores, memory.md / soul.md / identity.md, forgetting, training opt-out, the sentinel |
| [voice and calls](docs/voice-calls.md) | live voice, avatars, phone calls |
| [spaces and artifacts](docs/spaces.md) | spaces, building your first space, documents, spreadsheets, images, code, web files |
| [feed, ideas, goals, tracking](docs/feed-goals.md) | what is verified and what is not, for each of the four |
| [muse mail and the wallet](docs/mail-wallet.md) | the @muse.ai address, stripe link, shop pay, paypal, the worked purchase |
| [connectors](docs/connectors.md) | every connector verified from meta's own posts, the launch set, small business |
| [devices](docs/devices.md) | muse charm, ai glasses, quest |
| [comparisons](docs/comparisons.md) | where muse wins and where it loses vs chatgpt, claude, gemini and grok |
| [recipes](docs/recipes.md) | six working recipes, code in `src/muse_guide/` |
| [gotchas](docs/gotchas.md) | the full list of things that will bite you |
| [verification](docs/verification.md) | what was verified, what could not be verified, and every source |

## practical bounds

- the app and the api are billed separately. a $100 maximum subscription buys zero api calls.
- prices and limits move fast and muse is seven weeks old. a number in this guide is a snapshot from december 6, 2026, not a promise.
- the free tier's usage limit is unpublished. power and maximum differ only in weekly tokens.
- wonder is not confirmed live in the app. do not buy a subscription expecting it.
- the feed tab, ideas tab mechanics, goals tab mechanics, and tracking as a distinct feature are not documented in any primary source found in this pass — the guide says so in [verification](docs/verification.md).
- shop pay and paypal are announced, not confirmed live. check the live app before promising a checkout route.

## share artwork

The repository social preview is a 1280 × 640 card in the guide's voice. The [1280 × 640 PNG](docs/assets/social-preview.png) and [editable SVG](docs/assets/social-preview.svg) are generated by [scripts/generate_social_preview.py](scripts/generate_social_preview.py); regenerate with `python3 scripts/generate_social_preview.py`. Only this optional artwork task requires Pillow. The card uses the official Muse mark (Meta Platforms, Inc., sourced from muse.ai), unaltered; the mark files live in `docs/assets/` as `muse-mark-color.png`, `muse-mark-white.png`, and `muse-mark-black.png`, with the source SVG as `muse-icon-official.svg`.

---

*built as a working draft. verify the numbers on the live docs before you spend money or ship anything. if something in here is wrong, it's wrong because muse changed it since december 6, 2026, not because anyone made it up.*

license: mit. do what you want with it, keep the notice.
