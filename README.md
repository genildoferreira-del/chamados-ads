# API de Chamados de Suporte

**Estudante:** Genildo da Silva Ferreira

## 1. Objetivo do Projeto

Este projeto consiste em uma API REST para gerenciamento de chamados de suporte técnico em memória, desenvolvida em Python com o framework **Flask** e gerenciada com **uv**, referente à Atividade #2 da disciplina.

## 2. Como Executar a Aplicação

Na raiz do projeto, sincronize as dependências e inicie o servidor:

```bash
uv sync --locked
uv run flask --app app run --host=0.0.0.0 --port=5000
```

O servidor ficará disponível em `http://localhost:5000/`.

## 3. Endpoints Disponíveis

* `GET /` — Verifica se a API está em funcionamento (Status `200`).
* `POST /chamados` — Cadastra um novo chamado em memória e retorna o objeto criado com `id` e `status: "aberto"` (Status `201`).
* `GET /chamados` — Lista todos os chamados cadastrados (Status `200`).
* `GET /chamados/{id}` — Consulta um chamado específico pelo identificador (Status `200` ou `404`).

## 4. Exemplo de Cadastro (`POST /chamados`)

**Requisição (JSON):**
```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

**Resposta (`201 Created`):**
```json
{
  "id": 1,
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media",
  "status": "aberto"
}
```
