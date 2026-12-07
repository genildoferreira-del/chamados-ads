# API de Chamados de Suporte

**Estudante:** Genildo da Silva Ferreira

## 1. Objetivo do Projeto
Este projeto consiste em uma API REST completa para gerenciamento de chamados de suporte tecnico em memoria, desenvolvida em Python com o framework **Flask**, documentada com **Flasgger (Swagger 2.0)** e gerenciada com a ferramenta **uv**, consolidando as entregas ate a Atividade #3 da disciplina.

## 2. Organizacao do Repositorio
A estrutura do projeto esta organizada da seguinte forma:

- **`app.py`**: codigo-fonte principal da aplicacao Flask, rotas CRUD e especificacoes Swagger.
- **`TESTES.md`**: registro detalhado dos testes manuais realizados via interface Swagger UI.
- **`pyproject.toml`**: configuracoes do projeto e declaracao das dependencias (`flask` e `flasgger`).
- **`uv.lock`**: registro das versoes exatas das dependencias instaladas.
- **`.gitignore`**: arquivos e diretorios ignorados pelo controle de versao (incluindo `.venv/` e `__pycache__/`).
- **`README.md`**: documentacao do projeto, identificacao do estudante e instrucoes de uso.

## 3. Instalacao das Dependencias
Certifique-se de ter o **uv** instalado em seu ambiente. Na raiz do projeto, execute o comando abaixo para criar o ambiente virtual e instalar as dependencias exatamente nas versoes definidas no `uv.lock`:

```bash
uv sync --locked
```

## 4. Como Executar a Aplicacao
Com as dependencias instaladas, inicie o servidor web do Flask na porta `5000` executando o comando abaixo na raiz do projeto:

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

Apos executar o comando, o servidor iniciara e ficara disponivel em `http://localhost:5000/`. Para encerrar a execucao, pressione `Ctrl + C` no terminal.

## 5. Documentacao Interativa (Swagger UI)
Com a aplicacao em execucao, acesse a documentacao interativa e a especificacao OpenAPI/Swagger 2.0 nos enderecos abaixo:

- **Swagger UI:** `http://localhost:5000/apidocs/`
- **Especificacao JSON:** `http://localhost:5000/apispec_1.json`

## 6. Endpoints Disponiveis

| Metodo | Rota | Descricao |
| :--- | :--- | :--- |
| `GET` | `/` | Verifica o status inicial da API (`200 OK`) |
| `POST` | `/chamados` | Cadastra um novo chamado com status inicial `aberto` (`201 Created`) |
| `GET` | `/chamados` | Lista todos os chamados cadastrados em memoria (`200 OK`) |
| `GET` | `/chamados/{id}` | Consulta um chamado especifico pelo ID (`200 OK` ou `404 Not Found`) |
| `PUT` | `/chamados/{id}` | Atualiza os dados de um chamado existente (`200 OK` ou `404 Not Found`) |
| `DELETE` | `/chamados/{id}` | Remove um chamado pelo ID (`204 No Content` ou `404 Not Found`) |
