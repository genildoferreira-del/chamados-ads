# API de Gestao de Chamados

API REST desenvolvida em Python com Flask e documentada com Flasgger (Swagger 2.0) para gerenciamento de chamados em memoria.

## Instalacao e Execucao

1. Instale as dependencias: `uv sync`
2. Inicie o servidor: `uv run flask --app app run`

## Documentacao Swagger

- **Swagger UI:** `http://127.0.0.1:5000/apidocs/`
- **Especificacao JSON:** `http://127.0.0.1:5000/apispec_1.json`

## Endpoints Disponiveis

- `GET /` - Verifica status da API
- `POST /chamados` - Cadastra um novo chamado
- `GET /chamados` - Lista todos os chamados
- `GET /chamados/{id}` - Consulta chamado por ID
- `PUT /chamados/{id}` - Atualiza chamado existente
- `DELETE /chamados/{id}` - Remove chamado por ID

## Autor

- **Nome:** Genildo da Silva Ferreira
