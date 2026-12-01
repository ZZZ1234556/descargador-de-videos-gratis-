
from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse
import json


class handler(BaseHTTPRequestHandler):

    def do_POST(self):
        try:
            length = int(self.headers.get("Content-Length", 0))

            if length <= 0 or length > 10000:
                return self.error("Solicitud inválida")

            data = json.loads(self.rfile.read(length))
            url = data.get("url", "").strip()

            parsed = urlparse(url)

            if parsed.scheme not in ("http", "https") or not parsed.hostname:
                return self.error("Enlace inválido")

            response = {
                "success": True,
                "message": "Enlace recibido correctamente",
                "host": parsed.hostname,
                "download_url": None
            }

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()

            self.wfile.write(json.dumps(response).encode())

        except Exception:
            self.error("No se pudo procesar el enlace")

    def error(self, message):
        self.send_response(400)
        self.send_header("Content-Type", "application/json")
        self.end_headers()

        self.wfile.write(
            json.dumps({"error": message}).encode()
        )
