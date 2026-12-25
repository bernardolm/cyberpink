#!/usr/bin/env python3
"""Servidor local do Cyberpink: entrega web/ e lê/grava data/perfil.json.

Uso: python3 server.py [porta]   (padrão 2077, só nesta máquina)
"""
import json
import os
import sys
import tempfile
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
PERFIL = RAIZ / "data" / "perfil.json"
LIMITE = 1_000_000


class Handler(SimpleHTTPRequestHandler):
    def _json(self, codigo, corpo):
        dados = json.dumps(corpo, ensure_ascii=False).encode()
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(dados)))
        self.end_headers()
        self.wfile.write(dados)

    def _local(self):
        # Impede que outro site aberto no navegador leia ou grave o perfil.
        porta = self.server.server_port
        hosts = {f"localhost:{porta}", f"127.0.0.1:{porta}"}
        origem = self.headers.get("Origin")
        return self.headers.get("Host") in hosts and (origem is None or origem in {f"http://{h}" for h in hosts})

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_GET(self):
        if self.path != "/api/perfil":
            return super().do_GET()
        if not self._local():
            return self._json(403, {"erro": "origem não permitida"})
        try:
            self._json(200, json.loads(PERFIL.read_text(encoding="utf-8")))
        except FileNotFoundError:
            self._json(200, {})
        except json.JSONDecodeError as e:
            self._json(500, {"erro": f"data/perfil.json inválido na linha {e.lineno}"})

    def do_PUT(self):
        if self.path != "/api/perfil":
            return self._json(404, {"erro": "rota inexistente"})
        if not self._local():
            return self._json(403, {"erro": "origem não permitida"})
        tamanho = int(self.headers.get("Content-Length") or 0)
        if not 0 < tamanho <= LIMITE:
            return self._json(413, {"erro": "tamanho inválido"})
        try:
            dados = json.loads(self.rfile.read(tamanho))
        except ValueError:
            return self._json(400, {"erro": "JSON inválido"})
        if not isinstance(dados, dict):
            return self._json(400, {"erro": "esperado um objeto"})
        PERFIL.parent.mkdir(exist_ok=True)
        fd, temporario = tempfile.mkstemp(dir=PERFIL.parent, suffix=".tmp")
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=2)
            f.write("\n")
        os.replace(temporario, PERFIL)
        self._json(200, {"ok": True})

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    porta = int(sys.argv[1]) if len(sys.argv) > 1 else 2077
    servidor = ThreadingHTTPServer(("127.0.0.1", porta), partial(Handler, directory=str(RAIZ / "web")))
    print(f"Cyberpink em http://localhost:{porta}  (Ctrl+C para parar)")
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        pass
