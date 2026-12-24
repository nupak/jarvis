# Деплой в локальной сети

1. `cp .env.example .env`, впишите `HA_TOKEN`.
2. В `config.toml` укажите адрес Home Assistant.
3. `docker compose up -d --build`

Хук: `POST http://<IP сервера>:18765/hook`, тело `{"service": "light.turn_on", "data": {"entity_id": "light.kitchen"}}`.

Порт открыт всей локальной сети. Без `JARVIS_HOOK_TOKEN` любое устройство в ней управляет домом.
UFW и fail2ban не настраиваются. Порт не пробрасывать на роутере.
Запросы с `{"text": ...}` заработают после добавления `[modules] llm` в `config.toml`.
