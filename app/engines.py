"""Наборы движков (STT, LLM, TTS). Новый движок: импортировать здесь и добавить в ENGINES."""
from .LLM.LocalLLM import LocalLLM
from .LLM.OpenAILLM import OpenAILLM
from .STT.LocalSTT import LocalSTT
from .STT.OpenAISTT import OpenAISTT
from .TTS.LocalTTS import LocalTTS
from .TTS.OpenAITTS import OpenAITTS

ENGINES = {
    "openai": (OpenAISTT, OpenAILLM, OpenAITTS),
    "local": (LocalSTT, LocalLLM, LocalTTS),
}
