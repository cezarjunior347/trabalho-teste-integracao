from http.server import BaseHTTPRequestHandler, HTTPServer
import json


class Handler(BaseHTTPRequestHandler):

    def do_POST(self):
        try:
            tamanho = int(self.headers.get("Content-Length", 0))
            corpo = self.rfile.read(tamanho).decode("utf-8")

            dados = json.loads(corpo)

            print("\n===== REQUISIÇÃO RECEBIDA =====")
            print("Payload:", dados)

            if (
                "id_estacao" not in dados
                or "temperatura" not in dados
                or "status" not in dados
            ):
                raise ValueError("Campos obrigatorios ausentes")

            temperatura = dados["temperatura"]
            status = dados["status"]

            if temperatura > 70 or status == "manutencao":
                resposta = {"bloquear": True}
            else:
                resposta = {"bloquear": False}

            print("Resposta enviada:", resposta)

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()

            self.wfile.write(json.dumps(resposta).encode())

        except Exception as erro:
            print("ERRO:", erro)

            self.send_response(400)
            self.send_header("Content-Type", "application/json")
            self.end_headers()

            resposta_erro = {"erro": str(erro)}

            print("Resposta enviada:", resposta_erro)

            self.wfile.write(json.dumps(resposta_erro).encode())


print("Servidor iniciado na porta 8001...")
print("Aguardando requisições...")

servidor = HTTPServer(("localhost", 8001), Handler)
servidor.serve_forever()