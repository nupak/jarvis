"""Базовый класс LLM."""
from abc import ABC, abstractmethod


PROMPT = "Ты голосовой ассистент. Отвечай по-русски, коротко, без разметки."


class BaseLLM(ABC):
    """Базовый класс языковой модели с историей диалога."""

    def __init__(self, prompt=PROMPT):
        self.history = [{"role": "system", "content": prompt}]

    @abstractmethod
    def complete(self, messages) -> str:
        """Вернуть ответ модели на список сообщений [{"role", "content"}]."""

    def ask(self, text) -> str:
        """Ответить на реплику и запомнить обе стороны."""
        question = {"role": "user", "content": text}
        answer = self.complete(self.history + [question])
        self.history += [question, {"role": "assistant", "content": answer}]
        return answer
