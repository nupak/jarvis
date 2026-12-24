import json, os, urllib.request

from .BaseTTS import BaseTTS


class LocalTTS(BaseTTS):
    """Локально: Piper в контейнере (docker-compose.yml). Адрес в PIPER_URL."""

    def synthesize(self, text):
        url = os.environ.get("PIPER_URL", "http://127.0.0.1:5001")
        req = urllib.request.Request(url, json.dumps({"text": text}).encode(), {"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.read()
