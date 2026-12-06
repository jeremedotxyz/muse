# verification — what was verified, and what could not be

## how this guide was researched

four researchers, one day — december 6, 2026 — all working from primary sources: meta newsroom (about.fb.com), meta's blog and help center (meta.com), meta ai (ai.meta.com), the meta model api docs (dev.meta.ai), the meta store, stripe's newsroom, and the app store / google play listings. direct fetches of muse.ai and dev.meta.ai were blocked in this environment (`control_plane_destination_blocked`); facts attributed to those domains come from the search engine's indexed text of the official pages, not from direct reads, and are marked as such below.

## what was verified

- muse's launch (sep 8, 2026, us, ios/android/web/whatsapp, 18+), the secure vm, the sentinel, and the launch capability list — meta newsroom launch post, read directly.
- muse spark (apr 8, 2026), spark 1.1 (jul 9, 2026, 1m context, subagent orchestration), spark 1.3, ember, wonder + wonder full (oct 12, 2026) — meta ai blog, meta newsroom, research.meta.ai model card (search snippet).
- api prices (spark $1.25/$0.15/$4.25, contributor $0.10/$0.002/$0.20, ember tiered, wonder $4/$0.20/$20, web search $2.50/1,000 queries) — dev.meta.ai pricing page via indexed text, corroborated by multiple secondary sources.
- consumer plans ($20 power / $100 maximum, monthly, same features) — launch coverage + help-center reporting via secondary sources; token figures secondary-corroborated.
- muse code plans ($5/$15/$50/$200) — dev.meta.ai subscriptions docs via indexed text.
- the apps (ios 18.0+, android `com.facebook.aura`, mac direct download, web, whatsapp) — app store / play listings and ai.meta.com/muse/download, read directly.
- the chrome extension (side panel, your chrome, chrome 137+, alt+shift+c, 200,000 users by nov 20, 2026) — meta help center browser page, read directly; wang's x announcement via secondary.
- the browser (secure vm browser, secure credentials store, approvals, take control, cookies) — meta help center, read directly.
- skills (built-in, automatic, examples) — meta help center, read directly.
- memory (memory.md, soul.md, identity.md editable; forget skill; reset; training opt-out on by default; confidential vm promised) — meta help center, read directly.
- voice (nov 5, 2026 rollout, us first, hundreds of voices, realtime avatar, interrupt) — meta newsroom, read directly.
- spaces (nov 6, 2026, describe-it-and-it-builds, sidebar/tabs/schedule, background updates, sharing "exploring") — meta newsroom, read directly.
- artifacts (file formats, workspace/library storage, sharing needs approval) — meta help center, read directly.
- ideas tab and goals tab (one line each in primary sources) — meta help center + launch post.
- muse mail (announced at connect, @muse.ai, agent's address) — meta connect recap, read directly.
- wallet (stripe link launch, one-time-use card, link purchase protections, approval before every purchase, muse never sees payment details) — meta newsroom launch post + stripe newsroom, read directly.
- connectors named in meta posts (canada, uk, small business, connect) — meta newsroom, read directly or via search snippets of the official posts.
- muse charm ($299, dec 3, 2026, 2-inch oled, 24-hour battery, verizon 5g 12 months included, 5mp/9mp cameras, fingerprint sensor) — meta newsroom + meta store, read directly.
- glasses ("in the coming months," sep 23, 2026) and the connect hardware lineup — meta connect recap, read directly.
- claude pricing — read directly from claude.com/pricing on december 6, 2026.
- the muse icon — wikimedia commons file:muse icon.svg, sourced from muse.ai, authored by meta platforms, inc. the mark is meta's trademark.

## what could not be verified

1. **the muse subscriptions help page** — exact url and text. token figures (500m/3b per week) and call allowances (10/20 per day) are secondary-corroborated only.
2. **the free tier's numeric cap** — meta publishes no number.
3. **muse.ai/subscriptions and muse.ai/chrome-extension pages** — direct fetches blocked; search-indexed text only.
4. **the meta model api pricing page (dev.meta.ai)** — direct fetch blocked; indexed text + secondary corroboration.
5. **the feed tab** — no help article, no newsroom post. prompt editor, schedule, controls: secondary-only.
6. **ideas tab mechanics** — layout, grouping, actions, publishing: secondary-only.
7. **goals tab mechanics** — workspaces, categories, plans/progress ui, check-in frequency: secondary-only.
8. **tracking as a distinct feature** — secondary-only.
9. **muse mail details** — help center article, rollout dates (nov 10 / nov 20, 2026), sending limits, deletion behavior: secondary-only.
10. **shop pay / paypal live status** — announced, not confirmed live.
11. **any cashback or promotion** — no primary source.
12. **muse on ai glasses shipped** — "in the coming months" only.
13. **muse on quest** — no primary source at all.
14. **muse charm details beyond the newsroom post** — ip54, usb-c, storage/ram/chip, dimensions/weight, post-year verizon price, december 31, 2027 activation deadline: secondary-only.
15. **the confidential vm** — promised "later this year" in september; no confirmation it shipped.
16. **windows app** — no native app per secondary sources; no primary statement either way.
17. **country launch dates beyond the us** — secondary trackers citing meta's regional announcements. canada's exact date varies by source.
18. **per-connector capabilities** — no meta page describing each connector's permissions was read.
19. **a complete official connector list** — meta doesn't publish one.
20. **helius/solana, places, health connect as meta built-ins** — no official meta source; treat as unverified/absent.
21. **chatgpt and grok current prices and model names on their own official pages** — not opened directly; secondary sources, and grok's pricing changed october 12, 2026.
22. **voice notes as a distinct feature, named voice catalogue** — not found in primary sources.
23. **captchas, bot checks, blocked sites** — the primary browser help page doesn't mention them.
24. **subagent depth limits / parallel caps** — no primary page states them.
25. **hooks / event-driven automations** — no primary documentation; `site:muse.ai` search for hooks returned nothing.
26. **the muse privacy policy's exact url** — hosted on muse.ai per secondary sources; do not cite a guessed url.
27. **a muse-specific brand asset / press-kit page, and the licence status of the wikimedia commons muse icon** — neither found.
28. **supported-language list, eu launch date** — meta has published neither.
29. **annual pricing** — no annual plan found in any source; absence not confirmed by meta.
30. **active memory / active focus details (nov 6, 2026)** — secondary summaries cite a meta ai research post with figures (2.4× less forgetting, 90% vs 76% on an eval). the primary post was not opened.

## sources

primary sources read directly or via search-indexed text on december 6, 2026:

- meta newsroom, "introducing muse: the world's first personal ai agent built for everyone," sep 8, 2026 — https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/
- meta newsroom, "introducing muse wonder models," oct 12, 2026 — https://about.fb.com/news/2026/10/introducing-muse-wonder-models/
- meta newsroom, "the biggest news from connect 2026," sep 23, 2026 — https://about.fb.com/news/2026/09/the-biggest-news-from-connect-2026/
- meta blog, "meta connect 2026: everything we announced," sep 23, 2026 — https://www.meta.com/blog/meta-connect-2026-everything-we-announced/
- meta newsroom, "introducing muse ai voice and expressive avatars," nov 5, 2026 — https://about.fb.com/news/2026/11/introducing-muse-ai-voice-expressive-avatars/
- meta newsroom, "introducing spaces: customize muse app," nov 6, 2026 — https://about.fb.com/news/2026/11/introducing-spaces-customize-muse-app/amp/
- meta newsroom, "meet muse charm: the on-the-go device made just for your muse," dec 3, 2026 — https://about.fb.com/news/2026/12/meet-muse-charm-the-on-the-go-device-made-just-for-your-muse/
- meta newsroom, "introducing muse in the uk," nov 24, 2026 — https://about.fb.com/news/2026/11/introducing-muse-in-the-uk-a-personal-ai-agent-you-control/
- meta newsroom, muse for small business, sep 29, 2026 — via meta newsroom feed
- meta ai, "introducing muse spark," apr 8, 2026 — https://ai.meta.com/blog/introducing-muse-spark-msl/
- meta ai, "introducing muse spark and the meta model api," jul 9, 2026 — https://ai.meta.com/blog/introducing-muse-spark-meta-model-api/
- meta ai, muse product page — https://ai.meta.com/muse/
- meta ai, muse for mac download — https://ai.meta.com/muse/download/
- meta model api, pricing and rate limits — https://dev.meta.ai/docs/pricing-rate-limits (indexed text; direct fetch blocked)
- meta model api, muse wonder — https://dev.meta.ai/models/muse-wonder (indexed text; direct fetch blocked)
- meta model api, muse code subscriptions — https://dev.meta.ai/docs/muse-code/subscriptions (indexed text)
- meta help center, "how your muse agent browses the web" — https://www.meta.com/help/superintelligence/2124746764949121/
- meta help center, data management / "what muse stores" — https://www.meta.com/help/superintelligence/2225571704857152/
- meta help center, "how muse works with skills" — https://www.meta.com/en-gb/help/superintelligence/2797651547267109/
- meta help center, artifacts — https://www.meta.com/help/superintelligence/2074655449783957/
- meta help center, purchases — https://www.meta.com/help/superintelligence/1436362127544482/
- meta help center, phone calls to businesses — https://www.meta.com/en-gb/help/superintelligence/4532990443643263/
- meta help center, getting started — https://www.meta.com/help/superintelligence/2188553592054114/
- meta store, muse charm — https://www.meta.com/muse-charm/
- muse.ai — https://muse.ai/ (search-indexed text; direct fetch blocked)
- muse.ai/business — https://muse.ai/business (search-indexed text)
- muse.ai/security-and-privacy — https://muse.ai/security-and-privacy (search-indexed text)
- platform.muse.ai docs — https://platform.muse.ai/docs (search-indexed text)
- stripe newsroom, "stripe helps meta muse shop with link," sep 8, 2026 — https://stripe.com/newsroom/news/stripe-helps-meta-muse-shop-with-link
- app store, "muse from meta" — https://apps.apple.com/us/app/muse-from-meta/id6760173601
- google play, "muse from meta" — https://play.google.com/store/apps/details?id=com.facebook.aura
- wikimedia commons, file:muse icon.svg (sourced from muse.ai, meta platforms, inc.) — https://commons.wikimedia.org/wiki/File:Muse_icon.svg

secondary sources cited where primary verification was not possible (see above): techcrunch (sep 8, oct 12, 2026), allaboutmuse.com, aidedex.com, layer3labs.io, superagnt.com, iadecider.com, openaimaster.com, nxdevsolutions.com, claude.com/pricing, gemini.google subscriptions, engadget (muse mail setup), smartscope.blog, heyhermes.app (privacy summary).

---

*back to [the guide](../README.md).*
