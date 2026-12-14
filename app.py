from pathlib import Path
from flask import Flask, request
from flasgger import Swagger
<<<<<<< HEAD
from db import get_db, init_app
=======
>>>>>>> 2f1c825840993242c8e0b490d5e5d94b817c8cf7

# Cria a instância da aplicação Flask habilitando o suporte à pasta 'instance/'
app = Flask(__name__, instance_relative_config=True)

<<<<<<< HEAD
# Define o caminho padrão do arquivo do banco de dados SQLite dentro de 'instance/'
app.config.from_mapping(
    DATABASE=Path(app.instance_path) / "chamados.sqlite",
)

# Garante que o diretório 'instance/' exista antes de qualquer operação no banco
Path(app.instance_path).mkdir(parents=True, exist_ok=True)

# Registra no app o fechamento automático da conexão e o comando CLI 'flask init-db'
init_app(app)

# Configurações gerais de rotas e arquivos estáticos do Swagger UI (Flasgger)
=======
>>>>>>> 2f1c825840993242c8e0b490d5e5d94b817c8cf7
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
<<<<<<< HEAD
    "specs_route": "/apidocs/",  # Endereço web onde a documentação ficará acessível
}

# Metadados exibidos no cabeçalho da documentação interativa
=======
    "specs_route": "/apidocs/",
}

>>>>>>> 2f1c825840993242c8e0b490d5e5d94b817c8cf7
swagger_template = {
    "swagger": "2.0",
    "info": {
        "title": "API de Gestão de Chamados",
<<<<<<< HEAD
        "description": "API REST desenvolvida em Flask com persistência em SQLite.",
=======
        "description": "API REST desenvolvida em Flask para gerenciamento de chamados em memória.",
>>>>>>> 2f1c825840993242c8e0b490d5e5d94b817c8cf7
        "version": "1.0.0",
    },
}

<<<<<<< HEAD
# Inicializa o Swagger vinculado à aplicação Flask
swagger = Swagger(app, config=swagger_config, template=swagger_template)
=======
swagger = Swagger(app, config=swagger_config, template=swagger_template)

chamados = []
proximo_id = 1
>>>>>>> 2f1c825840993242c8e0b490d5e5d94b817c8cf7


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
<<<<<<< HEAD
    # Retorna uma mensagem simples confirmando que o servidor está ativo
=======
>>>>>>> 2f1c825840993242c8e0b490d5e5d94b817c8cf7
    return {"mensagem": "API de chamados em funcionamento"}, 200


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
<<<<<<< HEAD
    # Lê o JSON enviado no corpo da requisição sem lançar exceção caso seja inválido
    dados = request.get_json(silent=True)
    if not isinstance(dados, dict):
        return {"mensagem": "Corpo da requisição inválido ou vazio"}, 400

    # Valida se todos os campos obrigatórios foram enviados e não estão vazios
    campos_obrigatorios = ["titulo", "descricao", "solicitante", "prioridade"]
    for campo in campos_obrigatorios:
        valor = dados.get(campo)
        if not isinstance(valor, str) or not valor.strip():
            return {"mensagem": f"O campo '{campo}' é obrigatório"}, 400

    # Remove espaços extras nas extremidades e define o status inicial padrão
    titulo = dados["titulo"].strip()
    descricao = dados["descricao"].strip()
    solicitante = dados["solicitante"].strip()
    prioridade = dados["prioridade"].strip()
    status = "aberto"
=======
    global chamados
    global proximo_id

    chamado = request.get_json(silent=True)
    if not chamado:
        return {"mensagem": "Corpo da requisição inválido ou vazio"}, 400

    campos_obrigatorios = ["titulo", "descricao", "solicitante", "prioridade"]
    for campo in campos_obrigatorios:
        if not chamado.get(campo):
            return {"mensagem": f"O campo '{campo}' é obrigatório"}, 400

    chamado["id"] = proximo_id
    chamado["status"] = "aberto"
>>>>>>> 2f1c825840993242c8e0b490d5e5d94b817c8cf7

    # Abre a conexão com o SQLite e insere o novo registro usando SQL parametrizado (?)
    db = get_db()
    cursor = db.execute(
        """
        INSERT INTO chamados (titulo, descricao, solicitante, prioridade, status)
        VALUES (?, ?, ?, ?, ?)
        """,
        (titulo, descricao, solicitante, prioridade, status),
    )
    # Confirma (persiste) a transação no arquivo do banco de dados
    db.commit()

    # Monta o dicionário de resposta recuperando o ID gerado automaticamente pelo SQLite
    novo_chamado = {
        "id": cursor.lastrowid,
        "titulo": titulo,
        "descricao": descricao,
        "solicitante": solicitante,
        "prioridade": prioridade,
        "status": status,
    }

    # Retorna o recurso criado com o código HTTP 201 (Created)
    return novo_chamado, 201

<<<<<<< HEAD
=======
    return chamado, 201
>>>>>>> 2f1c825840993242c8e0b490d5e5d94b817c8cf7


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
<<<<<<< HEAD
    # Consulta todos os registros da tabela ordenados pelo ID
    db = get_db()
    linhas = db.execute(
        "SELECT id, titulo, descricao, solicitante, prioridade, status FROM chamados ORDER BY id"
    ).fetchall()

    # Converte cada objeto sqlite3.Row em um dicionário Python serializável em JSON
    chamados = [dict(linha) for linha in linhas]
=======
>>>>>>> 2f1c825840993242c8e0b490d5e5d94b817c8cf7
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
<<<<<<< HEAD
    # Busca um único chamado filtrando pelo ID informado na URL
    db = get_db()
    linha = db.execute(
        "SELECT id, titulo, descricao, solicitante, prioridade, status FROM chamados WHERE id = ?",
        (chamado_id,),
    ).fetchone()

    # Se nenhum registro corresponder ao ID, retorna erro 404 (Not Found)
    if linha is None:
        return {"mensagem": "Chamado não encontrado"}, 404

    return dict(linha), 200

=======
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200

    return {"mensagem": "Chamado não encontrado"}, 404
>>>>>>> 2f1c825840993242c8e0b490d5e5d94b817c8cf7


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
          required:
            - titulo
            - descricao
            - solicitante
            - prioridade
            - status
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
<<<<<<< HEAD
    # Valida se o corpo da requisição é um JSON válido
    dados = request.get_json(silent=True)
    if not isinstance(dados, dict):
        return {"mensagem": "Corpo da requisição inválido ou vazio"}, 400

    # Valida todos os campos obrigatórios para atualização completa (PUT)
    campos_obrigatorios = ["titulo", "descricao", "solicitante", "prioridade", "status"]
    for campo in campos_obrigatorios:
        valor = dados.get(campo)
        if not isinstance(valor, str) or not valor.strip():
            return {"mensagem": f"O campo '{campo}' é obrigatório"}, 400

    titulo = dados["titulo"].strip()
    descricao = dados["descricao"].strip()
    solicitante = dados["solicitante"].strip()
    prioridade = dados["prioridade"].strip()
    status = dados["status"].strip()

    # Executa o UPDATE no banco preservando o ID original do chamado
    db = get_db()
    cursor = db.execute(
        """
        UPDATE chamados
        SET titulo = ?, descricao = ?, solicitante = ?, prioridade = ?, status = ?
        WHERE id = ?
        """,
        (titulo, descricao, solicitante, prioridade, status, chamado_id),
    )
    db.commit()

    # Verifica se alguma linha foi afetada; se rowcount for 0, o ID não existe no banco
    if cursor.rowcount == 0:
        return {"mensagem": "Chamado não encontrado"}, 404

    chamado_atualizado = {
        "id": chamado_id,
        "titulo": titulo,
        "descricao": descricao,
        "solicitante": solicitante,
        "prioridade": prioridade,
        "status": status,
    }

    return chamado_atualizado, 200


=======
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


>>>>>>> 2f1c825840993242c8e0b490d5e5d94b817c8cf7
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
      204:
        description: Chamado removido com sucesso (sem corpo)
      404:
        description: Chamado não encontrado
    """
<<<<<<< HEAD
    # Executa a exclusão do registro correspondente ao ID informado
    db = get_db()
    cursor = db.execute(
        "DELETE FROM chamados WHERE id = ?",
        (chamado_id,),
    )
    db.commit()

    # Se nenhuma linha foi removida, o chamado não existia no banco
    if cursor.rowcount == 0:
        return {"mensagem": "Chamado não encontrado"}, 404

    # Retorna resposta vazia com status 204 (No Content), conforme padrão REST
    return "", 204


# Permite iniciar o servidor diretamente executando 'python app.py'
if __name__ == "__main__":
    app.run(debug=True)
=======
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            chamados.pop(indice)
            return "", 204

    return {"mensagem": "Chamado não encontrado"}, 404
>>>>>>> 2f1c825840993242c8e0b490d5e5d94b817c8cf7
