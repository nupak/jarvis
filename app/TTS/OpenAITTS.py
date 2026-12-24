import json

from ..openai_api import post
from .BaseTTS import BaseTTS


class OpenAITTS(BaseTTS):
    """Синтез через OpenAI tts-1."""

    def synthesize(self, text):
        body = {"model": "tts-1", "voice": "sage", "input": text, "response_format": "wav"}
        return post("audio/speech", json.dumps(body).encode())
