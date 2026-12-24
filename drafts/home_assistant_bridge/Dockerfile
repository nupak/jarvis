# HTTP-хук моста. Сборка и запуск: см. deploy/README.md
FROM python:3.12-slim
WORKDIR /app
COPY *.py ./
USER nobody
CMD ["python", "home_assistant_bridge.py", "serve"]
