import json, os, urllib.request

from .BaseLLM import BaseLLM


class LocalLLM(BaseLLM):
    """Локально: Ollama в контейнере. OLLAMA_URL, OLLAMA_MODEL (по умолчанию llama3.2:3b)."""

    def complete(self, messages):
        body = {"model": os.environ.get("OLLAMA_MODEL", "llama3.2:3b"), "messages": messages, "stream": False}
        req = urllib.request.Request(os.environ.get("OLLAMA_URL", "http://127.0.0.1:11435") + "/api/chat", json.dumps(body).encode())
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.load(r)["message"]["content"]
