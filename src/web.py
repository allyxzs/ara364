#!/usr/bin/env python3
"""Despachante web do ARA 364 (só 127.0.0.1): o Maxima não traz
sockets; página, gráfico e API são calculados pelo núcleo Maxima
(bin/ara364), aqui só validamos parâmetros e entregamos respostas."""
import os, subprocess, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# rota -> (comando, [(parâmetro, padrão, mínimo, máximo)], tipo)
ROTAS = {
    "/": ("pagina", [], "text/html; charset=utf-8"),
    "/api/grafico.svg": ("grafico", [], "image/svg+xml; charset=utf-8"),
    "/api/grobner": ("api-grobner", [("caso", 1, 1, 3)],
                     "application/json; charset=utf-8"),
    "/api/hilbert": ("api-hilbert",
                     [("a", 2, 1, 6), ("b", 2, 1, 6)],
                     "application/json; charset=utf-8"),
    "/api/divisao": ("api-divisao",
                     [("ex", 3, 0, 12), ("ey", 0, 0, 12)],
                     "application/json; charset=utf-8"),
}


def nucleo(*args):
    r = subprocess.run([os.path.join(RAIZ, "bin", "ara364"), *args],
                       capture_output=True, text=True, encoding="utf-8")
    return r.stdout


class Ficha(BaseHTTPRequestHandler):
    def responder(self, codigo, tipo, corpo):
        dados = corpo.encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(dados)))
        self.end_headers()
        self.wfile.write(dados)

    def erro(self, codigo, mensagem):
        self.responder(codigo, "application/json; charset=utf-8",
                       '{"erro":"%s"}\n' % mensagem)

    def do_GET(self):
        url = urlparse(self.path)
        if url.path not in ROTAS:
            return self.erro(404, "rota não encontrada: " + url.path)
        comando, params, tipo = ROTAS[url.path]
        qs = parse_qs(url.query)
        args = []
        for nome, padrao, minimo, maximo in params:
            bruto = qs.get(nome, [None])[0]
            try:
                valor = padrao if bruto is None else int(bruto)
            except ValueError:
                valor = None
            if valor is None or not (minimo <= valor <= maximo):
                return self.erro(
                    400, "parâmetro %s fora do intervalo [%s, %s]"
                    % (nome, minimo, maximo))
            args.append(str(valor))
        self.responder(200, tipo, nucleo(comando, *args))

    def nao_get(self):
        self.erro(405, "método não permitido")

    do_POST = do_PUT = do_DELETE = do_PATCH = nao_get

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    porta = int(sys.argv[1]) if len(sys.argv) > 1 else 3640
    print("ARA 364 ouvindo em http://127.0.0.1:%d/ (Ctrl+C para parar)" % porta)
    HTTPServer(("127.0.0.1", porta), Ficha).serve_forever()
