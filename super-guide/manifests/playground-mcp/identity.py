"""Supply the current projected credential to the router's internal auth subrequest."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


class Identity(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/identity":
            self.send_error(404)
            return
        try:
            token = Path("/var/run/mortgage/token").read_text().strip()
        except OSError:
            token = ""
        if not token:
            self.send_error(503)
            return
        self.send_response(204)
        self.send_header("X-Gateway-Authorization", "Bearer " + token)
        self.end_headers()

    def log_request(self, code="-", size="-"):
        pass


if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", 8091), Identity).serve_forever()
