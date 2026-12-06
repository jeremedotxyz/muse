# ask.py — ask muse spark a question via the meta model api.
# needs META_API_KEY (https://dev.meta.ai). openai-compatible chat completions.
import os
import sys

import requests

API_URL = "https://api.meta.ai/v1/chat/completions"
MODEL = "muse-spark-1.3"


def ask(question: str, model: str = MODEL) -> str:
    key = os.getenv("META_API_KEY")
    if not key:
        raise RuntimeError("set META_API_KEY first (see config/.env.example)")
    resp = requests.post(
        API_URL,
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
        json={
            "model": model,
            "messages": [
                {"role": "system", "content": "you are a helpful assistant. lowercase only. dry. no hype."},
                {"role": "user", "content": question},
            ],
        },
        timeout=60,
    )
    resp.raise_for_status()
    return resp.json()["choices"][0]["message"]["content"]


if __name__ == "__main__":
    print(ask(" ".join(sys.argv[1:]) or "explain why the sky is blue in one sentence"))
