"""Проверка без сети и микрофона: python3 tests/test_voice.py"""
import io, json, os, sys, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from app.LLM import BaseLLM, LocalLLM, OpenAILLM
from app.STT import BaseSTT, LocalSTT, OpenAISTT
from app.TTS import BaseTTS, LocalTTS, OpenAITTS

sent = []


def fake(path, body, content_type="application/json"):
    sent.append((path, body, content_type))
    if path == "audio/transcriptions":
        return json.dumps({"text": " привет "}).encode()
    if path == "audio/speech":
        return b"WAV"
    return json.dumps({"choices": [{"message": {"content": "здравствуйте"}}]}).encode()


OpenAISTT.post = OpenAILLM.post = OpenAITTS.post = fake
assert OpenAISTT.OpenAISTT().transcribe(__file__) == "привет"
assert b'name="file"' in sent[0][1] and "boundary=" in sent[0][2]
model = OpenAILLM.OpenAILLM()
assert model.ask("привет") == "здравствуйте"
assert [m["role"] for m in model.history] == ["system", "user", "assistant"]
assert OpenAITTS.OpenAITTS().synthesize("привет") == b"WAV"

class Reply(io.BytesIO):
    def __enter__(self): return self
    def __exit__(self, *a): pass


replies = {"/inference": b'{"text": " ok "}', "/api/chat": b'{"message": {"content": "ok"}}', ":5001": b"WAV"}
urllib.request.urlopen = lambda req, timeout: Reply(next(v for k, v in replies.items() if req.full_url.endswith(k)))
assert LocalSTT.LocalSTT().transcribe(__file__) == "ok"
assert LocalLLM.LocalLLM().ask("привет") == "ok"
assert LocalTTS.LocalTTS().synthesize("привет") == b"WAV"
for base in (BaseSTT.BaseSTT, BaseLLM.BaseLLM, BaseTTS.BaseTTS):
    try:
        base()
    except TypeError:
        pass
    else:
        raise AssertionError(f"{base.__name__} должен быть абстрактным")
print("OK")

# запись останавливается, даже если ввод оборвался
import builtins, subprocess
stopped = []


class Rec:
    def __init__(self, *a, **k): pass
    def communicate(self, data): stopped.append(data)


def eof(*a):
    raise EOFError


subprocess.Popen, builtins.input = Rec, eof
try:
    OpenAISTT.OpenAISTT().record("x.wav")
except EOFError:
    pass
assert stopped == [b"q"]
print("OK")
