#!/usr/bin/env python3
"""Точка входа: выбор набора движков и цикл разговора. Наборы описаны в app/engines.py.

LOCAL=1 — локальные движки (docker compose up), иначе OpenAI.
"""
import os

from app.engines import ENGINES
from app.LLM.BaseLLM import BaseLLM
from app.STT.BaseSTT import BaseSTT
from app.TTS.BaseTTS import BaseTTS


def loop(stt: BaseSTT, llm: BaseLLM, tts: BaseTTS):
    while True:
        input("Enter — начать запись. ")
        text = stt.listen()
        if not text:
            continue
        print("Вы:", text)
        answer = llm.ask(text)
        print("Ассистент:", answer)
        tts.say(answer)


if __name__ == "__main__":
    stt, llm, tts = ENGINES["local" if os.environ.get("LOCAL") == "1" else "openai"]
    try:
        loop(stt(), llm(), tts())
    except (KeyboardInterrupt, EOFError):
        print()
