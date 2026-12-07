from flask import Flask, request

app = Flask(__name__)

"""
Variáveis para salvar os dados do chamado -- TEMPORÁRIO
"""
chamados = []
proximo_id = 1

"""
ROTAS da aplicação:
"""

@app.get("/")
def inicio():
    """Rota inicial da aplicacao"""
    return {
        "mensagem": "API de chamados em funcionamento"
    }

@app.post("/chamados")
def create_chamado():
    """Salva o chamado"""
    global chamados
    global proximo_id

    chamado = request.get_json()

    # Adiciona o id e o status inicial exigido
    chamado["id"] = proximo_id
    chamado["status"] = "aberto"

    chamados.append(chamado)
    proximo_id += 1

    # Retorna direto o chamado criado e o status 201
    return chamado, 201

@app.get("/chamados")
def get_chamados():
    return chamados, 200

@app.get("/chamados/<int:chamado_id>")
def get_chamado_by_id(chamado_id):
    """Retorna o chamado que tem id == chamado_id"""    
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200

    # Ajustado de "message" para "mensagem"
    return {"mensagem": "Chamado não encontrado"}, 404

@app.put("/chamados/<int:chamado_id>")
def update_chamado(chamado_id):
    # 1 - Localizar o chamado que o usuário/cliente quer editar
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            # 2 - obter os dados do cliente
            dados = request.get_json()

            # 3 - atualizar as informações
            dados["id"] = chamado_id
            chamados[indice] = dados

            # 4 - retornar o resultado para o cliente
            return {
                "message": "Chamado editado",
                "chamado": dados
            }, 200

    return {"message": "Chamado não encontrado"}, 404

