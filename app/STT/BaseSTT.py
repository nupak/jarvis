"""Базовый класс STT."""
import os, subprocess, tempfile, uuid

from abc import ABC, abstractmethod


def multipart(path, **fields):
    """Тело multipart/form-data с аудиофайлом -> (bytes, Content-Type)."""
    b = uuid.uuid4().hex
    with open(path, "rb") as f:
        audio = f.read()
    head = "".join(f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n' for k, v in fields.items())
    head += f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="a.wav"\r\nContent-Type: audio/wav\r\n\r\n'
    return head.encode() + audio + f"\r\n--{b}--\r\n".encode(), f"multipart/form-data; boundary={b}"


class BaseSTT(ABC):
    """Базовый класс распознавания речи."""

    def record(self, path):
        """Записать WAV 16 кГц моно в path. Push-to-talk, Enter останавливает."""
        # ponytail: микрофон macOS по умолчанию; на колонке переопределить под ALSA + VAD
        p = subprocess.Popen(
            ["ffmpeg", "-loglevel", "error", "-y", "-f", "avfoundation", "-i", ":default", "-ac", "1", "-ar", "16000", path],
            stdin=subprocess.PIPE,
        )
        try:
            input("Говорите. Enter — стоп. ")
        finally:
            p.communicate(b"q")  # иначе при обрыве ввода ffmpeg продолжит писать микрофон

    @abstractmethod
    def transcribe(self, path) -> str:
        """Распознать аудиофайл и вернуть текст."""

    def listen(self) -> str:
        """Записать фразу и вернуть её текст."""
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "in.wav")
            self.record(path)
            return self.transcribe(path)
