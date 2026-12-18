import json
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from .core import CONFIG,analyze,demo
from .web import PAGINA
class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args): pass
    def _json(self,code,obj):
        body=json.dumps(obj,ensure_ascii=False).encode()
        self.send_response(code);self.send_header("Content-Type","application/json; charset=utf-8")
        self.send_header("Content-Length",str(len(body)));self.end_headers();self.wfile.write(body)
    def do_GET(self):
        if self.path=="/":
            body=PAGINA.encode();self.send_response(200)
            self.send_header("Content-Type","text/html; charset=utf-8");self.send_header("Content-Length",str(len(body)))
            self.end_headers();self.wfile.write(body)
        elif self.path=="/api/health": self._json(200,{"ok":True,"agente":f"ara{CONFIG['n']}","porta":CONFIG["port"]})
        elif self.path=="/api/demo": self._json(200,demo())
        else: self._json(404,{"error":"not found"})
    def do_POST(self):
        if self.path not in ("/api/"+CONFIG["cmd"],"/api/analyze"):
            self._json(404,{"error":"not found"});return
        try:
            length=int(self.headers.get("Content-Length",0))
            data=json.loads(self.rfile.read(length) or b"{}")
            self._json(200,analyze(data))
        except Exception as exc: self._json(400,{"error":str(exc)})
def make_server(port=None):
    return ThreadingHTTPServer(("127.0.0.1",CONFIG["port"] if port is None else port),Handler)
def serve(port=None):
    srv=make_server(port);print(f"ARA {CONFIG['n']} {CONFIG['name']} at http://127.0.0.1:{srv.server_address[1]}/",flush=True)
    srv.serve_forever()
