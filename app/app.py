import json
import os
import socket
from http.server import BaseHTTPRequestHandler, HTTPServer

GREETING = os.environ.get("GREETING", "Привет")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = json.dumps({
            "message": GREETING,
            "hostname": socket.gethostname(),
            "path": self.path,
        }, ensure_ascii=False).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(body)

print("Сервер запущен на порту 8000", flush=True)
HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
