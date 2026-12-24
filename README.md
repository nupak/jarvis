# Jarvis

Голосовой ассистент на Python без внешних зависимостей.

## Голосовой режим (только macOS)

Нужны [uv](https://docs.astral.sh/uv/), `ffmpeg` и ключ OpenAI.

```bash
export OPENAI_API_KEY=...
uv run main.py
```

Enter — начать запись, ещё Enter — стоп. Выход — Ctrl+C. Модель меняется переменной `LLM_MODEL`.

### Локально, без OpenAI

Движки (Ollama, whisper.cpp, Piper) работают в контейнерах, микрофон и динамик на хосте.

```bash
docker compose up -d --build   # первый раз скачивает несколько ГБ
LOCAL=1 uv run main.py
```

Docker на Mac не использует GPU. Если своя Ollama быстрее: `OLLAMA_URL=http://127.0.0.1:11434`.

## Как это будет работать с Home Assistant

План, интеграция ещё не сделана.

```mermaid
flowchart TD
    S[Колонка] -->|голос| HA[Home Assistant]
    HA <-->|звук / текст| STT[STT]
    HA --> Q{Шаблон подошёл?}
    Q -->|да| A[Действие в доме и текст ответа]
    Q -->|нет| LLM[LLM: действие или текст]
    LLM --> A
    A --> TTS[TTS: текст в звук]
    TTS -->|звук через HA| S
```

## Черновики

[drafts/home_assistant_bridge](drafts/home_assistant_bridge/) — мост к Home Assistant с Docker и деплоем.

## Тесты

```bash
uv run tests/test_voice.py
```

## Лицензия

[MIT](LICENSE)
