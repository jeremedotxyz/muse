# sitecheck.py — checks that muse's public pages are alive.
# muse.ai, the mac download page, the charm store page, the model api
# pricing page. prints status codes and whether the expected content is
# present. useful before you quote a url from this guide to anyone — if
# meta moved the page, this is how you find out. no key needed.
import requests

UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"}

PAGES = [
    ("muse.ai", "https://muse.ai/", "muse"),
    ("mac download", "https://ai.meta.com/muse/download/", "muse"),
    ("muse charm store", "https://www.meta.com/muse-charm/", "charm"),
    ("model api pricing", "https://dev.meta.ai/docs/pricing-rate-limits", "pricing"),
]


def check(url: str, marker: str) -> dict:
    try:
        resp = requests.get(url, headers=UA, timeout=30)
        return {
            "url": url,
            "status": resp.status_code,
            "marker_found": marker.lower() in resp.text.lower(),
            "bytes": len(resp.content),
        }
    except requests.RequestException as e:
        return {"url": url, "status": "error", "marker_found": False, "bytes": 0, "error": str(e)}


def sitecheck() -> list:
    return [check(url, marker) for _, url, marker in PAGES]


if __name__ == "__main__":
    for name, result in zip([p[0] for p in PAGES], sitecheck()):
        status = result["status"]
        mark = "marker found" if result.get("marker_found") else "marker MISSING"
        print(f"{name}: {status} ({mark}, {result['bytes']} bytes)")
