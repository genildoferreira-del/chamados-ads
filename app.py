from flask import Flask, request
from flasgger import Swagger

app = Flask(__name__)

swagger_config = {
    "headers": [],
    "specs": [
        {
            "endpoint": "apispec_1",
            "route": "/apispec_1.json",
            "rule_filter": lambda rule: True,
            "model_filter": lambda tag: True,
        }
    ],
    "static_url_path": "/flasgger_static",
    "swagger_ui": True,
    "specs_route": "/apidocs/",
}

swagger_template = {
    "swagger": "2.0",
    "info": {
        "title": "API de Gestão de Chamados",
        "description": "API REST desenvolvida em Flask para gerenciamento de chamados em memória.",
        "version": "1.0.0",
    },
}

swagger = Swagger(app, config=swagger_config, template=swagger_template)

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
    """
    Rota inicial da aplicação
    ---
    tags:
      - Status
    responses:
      200:
        description: API de chamados em funcionamento
    """
    return {
        "mensagem": "API de chamados em funcionamento"
    }, 200


@app.post("/chamados")
def create_chamado():
    """
    Salva um novo chamado
    ---
    tags:
      - Chamados
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - prioridade
          properties:
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora não aparece na rede
            solicitante:
              type: string
              example: Ana Mercia
            prioridade:
              type: string
              example: media
    responses:
      201:
        description: Chamado criado com sucesso
      400:
        description: Dados obrigatórios ausentes ou inválidos
    """
    global chamados
    global proximo_id

    chamado = request.get_json(silent=True)
    if not chamado:
        return {"mensagem": "Corpo da requisição inválido ou vazio"}, 400

    campos_obrigatorios = ["titulo", "descricao", "solicitante", "prioridade"]
    for campo in campos_obrigatorios:
        if not chamado.get(campo):
            return {"mensagem": f"O campo '{campo}' é obrigatório"}, 400

    # Adiciona o id e o status inicial exigido
    chamado["id"] = proximo_id
    chamado["status"] = "aberto"

    chamados.append(chamado)
    proximo_id += 1

    # Retorna direto o chamado criado e o status 201
    return chamado, 201


@app.get("/chamados")
def get_chamados():
    """
    Lista todos os chamados cadastrados
    ---
    tags:
      - Chamados
    responses:
      200:
        description: Lista de chamados retornada com sucesso
    """
    return chamados, 200


@app.get("/chamados/<int:chamado_id>")
def get_chamado_by_id(chamado_id):
    """
    Retorna o chamado que tem id == chamado_id
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: ID do chamado
    responses:
      200:
        description: Chamado encontrado
      404:
        description: Chamado não encontrado
    """
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200

    return {"mensagem": "Chamado não encontrado"}, 404


@app.put("/chamados/<int:chamado_id>")
def update_chamado(chamado_id):
    """
    Atualiza um chamado existente pelo ID
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: ID do chamado
      - in: body
        name: body
        required: true
        schema:
          type: object
          properties:
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora não aparece na rede
            solicitante:
              type: string
              example: Ana Mercia
            prioridade:
              type: string
              example: alta
            status:
              type: string
              example: em andamento
    responses:
      200:
        description: Chamado editado com sucesso
      400:
        description: Dados inválidos
      404:
        description: Chamado não encontrado
    """
    dados = request.get_json(silent=True)
    if not dados:
        return {"mensagem": "Corpo da requisição inválido ou vazio"}, 400

    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            for campo in ["titulo", "descricao", "solicitante", "prioridade", "status"]:
                if campo in dados and dados[campo] is not None:
                    chamados[indice][campo] = dados[campo]

            return chamados[indice], 200

    return {"mensagem": "Chamado não encontrado"}, 404


@app.delete("/chamados/<int:chamado_id>")
def delete_chamado(chamado_id):
    """
    Remove um chamado existente pelo ID
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: ID do chamado
    responses:
      200:
        description: Chamado removido com sucesso
      404:
        description: Chamado não encontrado
    """
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            chamados.pop(indice)
            return {"mensagem": "Chamado removido com sucesso"}, 200

    return {"mensagem": "Chamado não encontrado"}, 404