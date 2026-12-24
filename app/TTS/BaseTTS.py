"""Базовый класс TTS."""
import subprocess, tempfile

from abc import ABC, abstractmethod


class BaseTTS(ABC):
    """Базовый класс синтеза речи."""

    @abstractmethod
    def synthesize(self, text) -> bytes:
        """Вернуть WAV с озвученным текстом."""

    def play(self, path):
        """Проиграть аудиофайл (macOS)."""
        subprocess.run(["afplay", path], check=True)

    def say(self, text):
        """Озвучить текст."""
        with tempfile.NamedTemporaryFile(suffix=".wav") as f:
            f.write(self.synthesize(text))
            f.flush()
            self.play(f.name)
