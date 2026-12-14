# API de Chamados de Suporte

**Estudante:** Genildo da Silva Ferreira

## 1. Objetivo do Projeto
Este projeto consiste em uma API REST completa para gerenciamento de chamados de suporte técnico com **persistência em banco de dados SQLite**, desenvolvida em Python com o framework **Flask**, documentada com **Flasgger (Swagger 2.0)** e gerenciada com a ferramenta **uv**, consolidando as entregas da Atividade #4 da disciplina.

## 2. Organização do Repositório
A estrutura do projeto está organizada da seguinte forma:

- **`app.py`**: código-fonte principal da aplicação Flask, rotas CRUD, validações e especificações Swagger.
- **`db.py`**: módulo de gerenciamento de conexão com o banco SQLite e registro do comando CLI `init-db`.
- **`schema.sql`**: script SQL com a definição idempotente da tabela `chamados` (`CREATE TABLE IF NOT EXISTS`).
- **`TESTES.md`**: registro detalhado dos testes manuais de persistência realizados via interface Swagger UI.
- **`pyproject.toml`**: configurações do projeto e declaração das dependências (`flask` e `flasgger`).
- **`uv.lock`**: registro das versões exatas das dependências instaladas.
- **`.gitignore`**: arquivos e diretórios ignorados pelo controle de versão (incluindo `.venv/`, `__pycache__/` e `instance/`).
- **`README.md`**: documentação do projeto, identificação do estudante e instruções de uso.

## 3. Requisitos e Instalação das Dependências
Certifique-se de ter o **Python 3.12+** e o gerenciador **uv** instalados em seu ambiente. Na raiz do projeto, execute o comando abaixo para criar o ambiente virtual e instalar as dependências exatamente nas versões definidas no `uv.lock`:

```bash
uv sync --locked