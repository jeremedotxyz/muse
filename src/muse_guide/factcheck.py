# factcheck.py — fact-check a claim with muse spark.
# plain chat completions with a strict prompt. it does NOT use the api's
# web-search grounding tool — that request shape was not verified against
# meta's live docs in this pass. check the current api docs before wiring
# live search in. needs META_API_KEY.
import os
import sys

import requests

API_URL = "https://api.meta.ai/v1/chat/completions"
MODEL = "muse-spark-1.3"


def factcheck(claim: str) -> str:
    key = os.getenv("META_API_KEY")
    if not key:
        raise RuntimeError("set META_API_KEY first (see config/.env.example)")
    resp = requests.post(
        API_URL,
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
        json={
            "model": MODEL,
            "messages": [
                {
                    "role": "user",
                    "content": (
                        "fact-check this claim. answer with: verdict "
                        "(true / false / unverified / misleading), a two-sentence "
                        "explanation, and the best primary source url. "
                        f"claim: {claim}"
                    ),
                }
            ],
        },
        timeout=60,
    )
    resp.raise_for_status()
    return resp.json()["choices"][0]["message"]["content"]


if __name__ == "__main__":
    print(factcheck(" ".join(sys.argv[1:]) or "the bengaluru metro is free on sundays"))
