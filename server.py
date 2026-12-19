#!/usr/bin/env python3
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "data.json"
DEFAULT = {
    "monthTotal": "1028,60 €",
    "donors": [
        {"name": "Traktoristas", "amount": "918 €"},
        {"name": "Vasee", "amount": "100 €"},
        {"name": "Deividas", "amount": "10,60 €"}
    ],
    "goalTitle": "Ant PC",
    "goalCurrent": 1700,
    "goalTarget": 1053
}

def load_data():
    try:
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except Exception:
        return DEFAULT.copy()

class Handler(BaseHTTPRequestHandler):
    def send_bytes(self, status, content, content_type):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(content)

    def do_GET(self):
        if self.path.startswith("/api/data"):
            payload = json.dumps(load_data(), ensure_ascii=False).encode("utf-8")
            return self.send_bytes(200, payload, "application/json; charset=utf-8")
        page = "overlay.html" if self.path.startswith("/overlay") else "control.html"
        file = ROOT / page
        return self.send_bytes(200, file.read_bytes(), "text/html; charset=utf-8")

    def do_POST(self):
        if not self.path.startswith("/api/data"):
            return self.send_bytes(404, b"Not found", "text/plain")
        try:
            length = int(self.headers.get("Content-Length", "0"))
            data = json.loads(self.rfile.read(length).decode("utf-8"))
            DATA_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
            return self.send_bytes(200, b'{"ok":true}', "application/json")
        except Exception as exc:
            return self.send_bytes(400, json.dumps({"error": str(exc)}).encode(), "application/json")

    def log_message(self, fmt, *args):
        print(fmt % args)

if __name__ == "__main__":
    print("\\nTOP MONTH paleistas!")
    print("Valdymas Chrome: http://127.0.0.1:8765/")
    print("TikTok LIVE Studio overlay: http://127.0.0.1:8765/overlay")
    print("Palik si langa atidaryta transliacijos metu. Sustabdymas: Ctrl+C\\n")
 import os; port = int(os.environ.get("PORT", 8765)); ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()

