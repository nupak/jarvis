"""Проверка с фейковым HA и фейковыми модулями: python3 test_home_assistant_bridge.py"""
import json, os, subprocess, sys, tempfile, threading
from http.server import BaseHTTPRequestHandler, HTTPServer

calls = []

class FakeHA(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        self.send_response(200); self.end_headers()
        self.wfile.write(json.dumps([{"entity_id": "light.kitchen", "state": "off"}, {"entity_id": "lock.door", "state": "locked"}]).encode())
    def do_POST(self):
        calls.append((self.path, json.loads(self.rfile.read(int(self.headers["Content-Length"])))))
        self.send_response(200); self.end_headers(); self.wfile.write(b"[]")

srv = HTTPServer(("127.0.0.1", 0), FakeHA)
threading.Thread(target=srv.serve_forever, daemon=True).start()

llm = """python3 -c "import json;print(json.dumps({'say':'ok','actions':[{'service':'light.turn_on','data':{'entity_id':'light.kitchen'}},{'service':'lock.unlock','data':{'entity_id':'lock.door'}}]}))" """
cfg = f'[ha]\nurl="http://127.0.0.1:{srv.server_port}"\n[modules]\nllm={json.dumps(llm)}\n'
with tempfile.NamedTemporaryFile("w", suffix=".toml", delete=False) as f:
    f.write(cfg)
env = {**os.environ, "HA_TOKEN": "x", "JARVIS_CONFIG": f.name}
r = subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "home_assistant_bridge.py"), "ask", "включи свет"], env=env, capture_output=True, text=True)
assert r.returncode == 0, r.stderr
assert calls == [("/api/services/light/turn_on", {"entity_id": "light.kitchen"})], calls  # lock заблокирован
assert "blocked" in r.stderr and "ok" in r.stdout
print("OK")
