"""Один запрос к OpenAI API (stdlib). Ключ: export OPENAI_API_KEY=..."""
import os, urllib.request


def post(path, body, content_type="application/json"):
    req = urllib.request.Request(
        "https://api.openai.com/v1/" + path,
        data=body,
        headers={"Authorization": "Bearer " + os.environ["OPENAI_API_KEY"], "Content-Type": content_type},
    )
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()
