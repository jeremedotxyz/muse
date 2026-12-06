# recipes — six things to actually build or do

every recipe below is a complete, runnable starting point. recipes 1 and 2 need a meta model api key (`META_API_KEY`); the rest need nothing but python and an internet connection. the code lives in `src/muse_guide/`; this page explains what each one does and how to run it.

### recipe 0: the no-code briefing (do this first)

before you write any code, do the thing muse is actually for. in chat, say:

> "every weekday at 7am, read my gmail from overnight and my calendar for today. send me a short briefing: anything that needs a reply, anything at risk of slipping, and my first three tasks. don't send anything to anyone else."

that's a scheduled task, a gmail connector, a calendar connector, and a filter — no code at all. it's also the fastest way to learn what muse is actually good at before you build anything custom.

### recipe 1: ask spark a question (the api, in five lines)

the smallest possible call to the model behind muse. chat completions, openai-compatible, base url `https://api.meta.ai/v1`. proves your key works and shows the request shape every other recipe builds on.

code: [`src/muse_guide/ask.py`](../src/muse_guide/ask.py)

```bash
export META_API_KEY="..."
PYTHONPATH=src python3 -m muse_guide.ask "explain why the sky is blue in one sentence"
```

### recipe 2: the fact-check bot

takes a claim, asks spark for a verdict (true / false / unverified / misleading), a two-sentence explanation, and the best primary source url. flagged honestly: this uses plain chat completions with a strict prompt. it does not use the api's web-search grounding tool, and the exact grounding request shape was not verified against meta's live docs in this pass — if you want live search in the loop, check the current api docs before wiring it in.

code: [`src/muse_guide/factcheck.py`](../src/muse_guide/factcheck.py)

```bash
PYTHONPATH=src python3 -m muse_guide.factcheck "the bengaluru metro is free on sundays"
```

### recipe 3: the price-drop watcher

muse's browser watches prices for you; this is the local version of the same job. fetch a public product page, pull the price-like text out of it, compare it to the last recorded price in a local json file, and print whether it moved. no key, no login, no credentials — it only reads public pages. the honest limit: it reads the page as fetched, not as rendered. javascript-heavy stores will hand you a shell with no price in it. that's the same wall muse's own browser hits, minus the browser.

code: [`src/muse_guide/pricecheck.py`](../src/muse_guide/pricecheck.py)

```bash
PYTHONPATH=src python3 -m muse_guide.pricecheck https://example.com/product
```

### recipe 4: the morning briefing builder

muse's 7am briefing, rebuilt locally: read a json file of overnight items and today's tasks, and print a short briefing — anything that needs a reply, anything at risk of slipping, and the first three tasks. the point isn't the script, it's the shape: a briefing is a filter, not a dump. if your briefing is longer than a screen, the filter is wrong.

code: [`src/muse_guide/morning.py`](../src/muse_guide/morning.py)

```bash
PYTHONPATH=src python3 -m muse_guide.morning tasks.json
```

### recipe 5: the goal tracker

a tiny local goal log: add a progress entry to a goal, list entries, show the streak. mirrors what the goals tab does — a goal, a plan, entries over time, check-ins — without any account. the file is yours; the format is json; nothing leaves the machine.

code: [`src/muse_guide/spacetracker.py`](../src/muse_guide/spacetracker.py)

```bash
PYTHONPATH=src python3 -m muse_guide.spacetracker add pct-2027 "hiked 12 miles"
PYTHONPATH=src python3 -m muse_guide.spacetracker show pct-2027
```

### recipe 6: the site checker

checks that muse's public pages are alive: muse.ai, the mac download page, the charm store page, the model api pricing page. prints status codes and whether the expected content is present. useful before you quote a url from this guide to anyone — if meta moved the page, this is how you find out.

code: [`src/muse_guide/sitecheck.py`](../src/muse_guide/sitecheck.py)

```bash
PYTHONPATH=src python3 -m muse_guide.sitecheck
```

*back to [the guide](../README.md).*
