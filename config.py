import os

exec(open("example.config.py", encoding="utf-8").read())

token = os.environ["BOT_TOKEN"]
secret_key = os.environ.get("SECRET_KEY", "najm-secret-2026")
import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot is running")
    def log_message(self, *args):
        pass

def run_server():
    port = int(os.environ.get("PORT", 10000))
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()

threading.Thread(target=run_server, daemon=True).start()

exec(open("example.config.py", encoding="utf-8").read())

token = os.environ["BOT_TOKEN"]
secret_key = os.environ.get("SECRET_KEY", "najm-secret-2026")
