"""LLM: текст пользователя -> ответ модели.

BaseLLM     — базовый класс. Хранит историю диалога; новый движок реализует только complete().
OpenAILLM   — OpenAI chat completions, модель из LLM_MODEL (по умолчанию gpt-4o-mini).
"""
