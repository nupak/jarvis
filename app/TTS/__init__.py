"""TTS (text-to-speech): текст -> голос из динамика.

BaseTTS     — базовый класс. Новый движок реализует только synthesize();
              проигрывание (play) общее и тоже переопределяется.
OpenAITTS   — синтез OpenAI tts-1, голос sage.
"""
