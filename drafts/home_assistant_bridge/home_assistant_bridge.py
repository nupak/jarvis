"""Home Assistant bridge: тонкий мост к Home Assistant. STT/LLM/TTS — внешние команды из config.toml.

  home_assistant_bridge.py states [domain]            список сущностей
  home_assistant_bridge.py call light.turn_on entity_id=light.kitchen brightness=120
  home_assistant_bridge.py ask "включи свет на кухне" текст -> llm -> действия в HA -> tts
  home_assistant_bridge.py listen                     цикл: stt -> ask
  home_assistant_bridge.py serve                      HTTP-хук: POST /hook {"text":..} или {"service":..,"data":{..}}
"""
import json, os, subprocess, sys, tomllib, urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

CFG = tomllib.load(open(os.environ.get("JARVIS_CONFIG", "config.toml"), "rb"))
MODS = CFG.get("modules", {})
# домены, которыми разрешено управлять; lock/alarm намеренно не включены
ALLOW = set(CFG.get("allow", ["light", "switch", "climate", "cover", "media_player", "scene", "fan"]))


def ha(path, body=None):
    req = urllib.request.Request(
        CFG["ha"]["url"].rstrip("/") + "/api/" + path,
        data=None if body is None else json.dumps(body).encode(),
        headers={"Authorization": "Bearer " + os.environ["HA_TOKEN"], "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=10) as r:
        return json.load(r)


def mod(name, inp=""):
    """Модуль = любая shell-команда: stdin -> stdout. Не задан — пропускаем."""
    if name not in MODS:
        return ""
    return subprocess.run(MODS[name], input=inp, capture_output=True, text=True, shell=True, check=True).stdout.strip()


def call(service, data=None):
    dom, svc = service.split(".")
    if dom not in ALLOW:
        raise PermissionError(f"domain not allowed: {dom}")
    return ha(f"services/{dom}/{svc}", data or {})


def ask(text):
    ents = [f"{s['entity_id']}={s['state']}" for s in ha("states") if s["entity_id"].split(".")[0] in ALLOW]
    # контракт llm: stdin {"text","entities"} -> stdout {"say": str, "actions": [{"service","data"}]}
    out = json.loads(mod("llm", json.dumps({"text": text, "entities": ents}, ensure_ascii=False)))
    for a in out.get("actions", []):
        try:
            call(a["service"], a.get("data"))
        except PermissionError as e:
            print("blocked:", e, file=sys.stderr)
    if out.get("say"):
        print(out["say"])
        mod("tts", out["say"])  # контракт tts: stdin текст
    return out


class Hook(BaseHTTPRequestHandler):
    def do_POST(self):
        tok = os.environ.get("JARVIS_HOOK_TOKEN")
        if tok and self.headers.get("Authorization") != "Bearer " + tok:
            return self.send_error(401)
        try:
            b = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))
            res = ask(b["text"]) if "text" in b else call(b["service"], b.get("data"))
            code, body = 200, json.dumps(res, ensure_ascii=False)
        except Exception as e:
            code, body = 400, json.dumps({"error": str(e)})
        self.send_response(code)
        self.end_headers()
        self.wfile.write(body.encode())


def main(a):
    cmd = a[0] if a else "help"
    if cmd == "states":
        for s in ha("states"):
            if not a[1:] or s["entity_id"].startswith(a[1] + "."):
                print(s["entity_id"], s["state"])
    elif cmd == "call":
        print(json.dumps(call(a[1], dict(kv.split("=", 1) for kv in a[2:]))))
    elif cmd == "ask":
        ask(" ".join(a[1:]))
    elif cmd == "listen":
        while t := mod("stt"):  # stt блокируется до фразы; пустой вывод = выход
            ask(t)
    elif cmd == "serve":
        h = CFG.get("hook", {})
        # ponytail: single-thread, без TLS; за reverse-proxy если наружу
        HTTPServer((h.get("host", "127.0.0.1"), h.get("port", 8765)), Hook).serve_forever()
    else:
        print(__doc__)




if __name__ == "__main__":
    main(sys.argv[1:])
