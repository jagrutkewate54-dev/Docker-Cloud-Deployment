"""Local container health probe demo."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        routes = {"/": {"service": "field-monitor", "version": os.getenv("VERSION", "dev")},
                  "/health": {"status": "ok"}}
        body = json.dumps(routes.get(self.path, {"error": "unknown route"})).encode()
        self.send_response(200 if self.path in routes else 404)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
