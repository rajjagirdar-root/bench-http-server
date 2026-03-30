from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from datetime import datetime, timezone


class Handler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def send_json(self, data, status=200):
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/":
            body = b"<html><body><h1>Hello from OAT</h1></body></html>"
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        elif self.path == "/api/status":
            self.send_json({"status": "ok", "server": "oat-bench"})
        elif self.path == "/api/time":
            self.send_json({"time": datetime.now(timezone.utc).isoformat()})
        else:
            self.send_response(404)
            self.end_headers()


if __name__ == "__main__":
    server = HTTPServer(("", 8080), Handler)
    print("Serving on port 8080")
    server.serve_forever()
