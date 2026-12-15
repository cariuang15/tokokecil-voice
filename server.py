#!/usr/bin/env python3
"""TokoKecil Voice — Twilio Voice webhook server (Python stdlib only).

Endpoints (point a Twilio number's Voice webhook at /voice):
  POST /voice          welcome + menu gather (speech or DTMF)
  POST /voice/order    parse speech/DTMF order, ask confirmation
  POST /voice/confirm  save confirmed order to orders.json
  GET  /orders         JSON list of saved orders (seller view)
  GET  /health         ok
Run: python3 server.py [port]   (default 8080)
"""
import json, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse
from app import voice
from app.orders import save_order, list_orders

class Handler(BaseHTTPRequestHandler):
    def _params(self):
        q = {k: v[0] for k, v in parse_qs(urlparse(self.path).query).items()}
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length).decode() if length else ""
        q.update({k: v[0] for k, v in parse_qs(body).items()})
        return q

    def _send(self, code, body, ctype="text/xml; charset=utf-8"):
        data = body.encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/health":
            self._send(200, "ok", "text/plain")
        elif path == "/orders":
            self._send(200, json.dumps(list_orders(), ensure_ascii=False), "application/json")
        elif path == "/voice":
            self._send(200, voice.welcome())
        else:
            self._send(404, "not found", "text/plain")

    def do_POST(self):
        path = urlparse(self.path).path
        params = self._params()
        if path == "/voice":
            self._send(200, voice.welcome())
        elif path == "/voice/order":
            xml, _ = voice.handle_order(params)
            self._send(200, xml)
        elif path == "/voice/confirm":
            xml, _ = voice.handle_confirm(params, save_order)
            self._send(200, xml)
        else:
            self._send(404, "not found", "text/plain")

    def log_message(self, *a):
        pass

if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
    print(f"TokoKecil Voice on http://127.0.0.1:{port}/voice")
    HTTPServer(("127.0.0.1", port), Handler).serve_forever()
