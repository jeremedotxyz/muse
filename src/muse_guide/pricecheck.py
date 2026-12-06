# pricecheck.py — the local version of muse's price-drop watch.
# fetch a public product page, pull price-like text out of it, compare with
# the last recorded price in prices.json, print whether it moved.
# no key, no login, no credentials — it only reads public pages.
# honest limit: it reads the page as fetched, not as rendered. javascript-
# heavy stores hand you a shell with no price in it.
import json
import os
import re
import sys

import requests

STORE = "prices.json"
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"}

PRICE_RE = re.compile(r"[$€£]\s?\d[\d,]*\.?\d{0,2}")


def find_prices(url: str) -> list:
    resp = requests.get(url, headers=UA, timeout=30)
    resp.raise_for_status()
    # strip tags, keep text — crude but honest about what it is
    text = re.sub(r"<[^>]+>", " ", resp.text)
    text = re.sub(r"\s+", " ", text)
    return sorted(set(PRICE_RE.findall(text)))


def check(url: str) -> str:
    prices = find_prices(url)
    store = {}
    if os.path.exists(STORE):
        with open(STORE) as f:
            store = json.load(f)
    previous = store.get(url)
    store[url] = prices
    with open(STORE, "w") as f:
        json.dump(store, f, indent=2)
    if not prices:
        return f"{url}: no price found on the fetched page (may be js-rendered)"
    if previous is None:
        return f"{url}: first check, saw {prices[:3]}"
    if prices == previous:
        return f"{url}: no change, still {prices[:3]}"
    return f"{url}: CHANGED {previous[:3]} -> {prices[:3]}"


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: python3 -m muse_guide.pricecheck <product url>")
        sys.exit(1)
    print(check(sys.argv[1]))
