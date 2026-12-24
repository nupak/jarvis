# Jarvis

Голосовой ассистент: микрофон -> STT -> LLM -> TTS -> динамик. Сейчас работает на macOS.

## Цель

Встроить локальный голосовой агент в сервер умного дома Home Assistant (HA).

Смысл проекта — не автоматизации, а компаньон: события дома льются в агента, он запоминает, сам дополняет правила и говорит, что сделать («Сэр, проветрите»). Подробности и другие идеи: `IDEAS.md`.

Пути интеграции (по документации HA, на практике не проверены):

- STT и TTS: протокол Wyoming (`wyoming-faster-whisper` / `wyoming-whisper-cpp`, `wyoming-piper`). HTTP-серверы из нашего compose HA напрямую не понимает.
- LLM: встроенная интеграция Ollama как conversation agent; управляет устройствами, открытыми в Assist.
- Свой код: custom_component с `SpeechToTextEntity`, `TextToSpeechEntity`, `ConversationEntity`.
- Колонка: `wyoming-satellite` устарел, замена — `OHF-Voice/linux-voice-assistant`.

## Команды

```bash
uv run main.py                                   # движки OpenAI, нужен OPENAI_API_KEY
docker compose up -d --build                     # локальные движки
LOCAL=1 uv run main.py                           # ассистент на локальных движках
uv run tests/test_voice.py                       # тест без сети и микрофона
```

## Структура

- `main.py` — единственная точка входа: выбор набора движков и цикл `loop()`.
- `app/engines.py` — наборы движков `ENGINES`.
- `app/{LLM,STT,TTS}/` — `Base*.py` (базовый класс), `OpenAI*.py`, `Local*.py` (адаптеры).
- `app/openai_api.py` — общая функция запроса к OpenAI.
- `docker-compose.yml` в корне, Dockerfile движков в `deploy/engines/`.
- `drafts/home_assistant_bridge/` — отложенный мост к Home Assistant, самостоятельный.

## Правила

- Только стандартная библиотека Python; зависимости через uv, если без них никак.
- Файл с классом называется как класс (`BaseTTS.py`), хотя это не по PEP 8.
- Новый движок: наследник `Base*` в своём файле и строка в `app/engines.py`.
- `__init__.py` движки не импортирует: тяжёлые зависимости грузятся только у выбранного.
- Ключи только в переменных окружения.
- Названия коммитов и заголовки PR — на английском.

## Работа с git

- Каждая задача в своей ветке: `feat/…`, `fix/…`, `chore/…`. В `main` напрямую не коммитить.
- Коммиты короткие, на английском, в повелительной форме: `Add Wyoming STT server`.
- PR: что сделано и как проверено. Сливает владелец репозитория после зелёного CI.
- CI (`.github/workflows/test.yml`) запускает тесты на каждый PR и на `main`.

## Локальные движки

| Роль | Движок | Адрес по умолчанию | Переменные |
|---|---|---|---|
| STT | whisper.cpp, `ggml-base` | 127.0.0.1:8080 | `WHISPER_URL` |
| LLM | Ollama, `llama3.2:3b` | 127.0.0.1:11435 | `OLLAMA_URL`, `OLLAMA_MODEL` |
| TTS | Piper, `ru_RU-irina-medium` | 127.0.0.1:5001 | `PIPER_URL` |

Docker на Mac не использует GPU; Ollama на хосте: `OLLAMA_URL=http://127.0.0.1:11434`.

## Не проверено

Разговор целиком с микрофоном, запросы к OpenAI, сборка и работа контейнеров.
