from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse
import json


class handler(BaseHTTPRequestHandler):

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        data = json.loads(self.rfile.read(length))

        url = data.get("url", "")
        parsed = urlparse(url)

        if parsed.scheme not in ("http", "https"):
            return self.error("Enlace inválido")

        if not parsed.netloc:
            return self.error("Enlace inválido")

        response = {
            "success": True,
            "message": "Enlace recibido",
            "download_url": url
        }

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()

        self.wfile.write(json.dumps(response).encode())

    def error(self, message):
        self.send_response(400)
        self.send_header("Content-Type", "application/json")
        self.end_headers()

        self.wfile.write(
            json.dumps({"error": message}).encode()
        )