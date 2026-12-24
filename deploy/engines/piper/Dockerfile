FROM python:3.12-slim
RUN pip install --no-cache-dir "piper-tts[http]"
RUN python -m piper.download_voices ru_RU-irina-medium --data-dir /voices
USER nobody
CMD ["python", "-m", "piper.http_server", "--host", "0.0.0.0", "--port", "5000", "--data-dir", "/voices", "-m", "ru_RU-irina-medium"]
