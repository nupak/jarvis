import json

from ..openai_api import post
from .BaseSTT import BaseSTT, multipart


class OpenAISTT(BaseSTT):
    """Распознавание через OpenAI whisper-1, язык русский."""

    def transcribe(self, path):
        body, content_type = multipart(path, model="whisper-1", language="ru")
        return json.loads(post("audio/transcriptions", body, content_type))["text"].strip()
