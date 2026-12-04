"""Local-only monitoring API and dashboard; no data leaves the machine."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json
from pulse import snapshot

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/api/metrics":
            body = json.dumps(snapshot()).encode()
            mime = "application/json"
        elif self.path == "/":
            body = Path(__file__).with_name("dashboard.html").read_bytes()
            mime = "text/html; charset=utf-8"
        else:
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 8080), Handler) as server:
        print("http://127.0.0.1:8080")
        server.serve_forever()
