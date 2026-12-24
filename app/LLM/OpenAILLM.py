import json, os

from ..openai_api import post
from .BaseLLM import BaseLLM


class OpenAILLM(BaseLLM):
    """Модель OpenAI."""

    def complete(self, messages):
        body = {"model": os.environ.get("LLM_MODEL", "gpt-4o-mini"), "messages": messages}
        return json.loads(post("chat/completions", json.dumps(body).encode()))["choices"][0]["message"]["content"]
