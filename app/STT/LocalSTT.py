import json, os, urllib.request

from .BaseSTT import BaseSTT, multipart


class LocalSTT(BaseSTT):
    """Локально: whisper.cpp в контейнере (docker-compose.yml). Адрес в WHISPER_URL."""

    def transcribe(self, path):
        url = os.environ.get("WHISPER_URL", "http://127.0.0.1:8080") + "/inference"
        body, content_type = multipart(path, language="ru", response_format="json")
        req = urllib.request.Request(url, body, {"Content-Type": content_type})
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.load(r)["text"].strip()
