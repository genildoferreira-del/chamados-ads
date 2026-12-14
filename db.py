import sqlite3
from pathlib import Path

import click
from flask import current_app, g
from flask.cli import with_appcontext


# conectar ao banco de dados
def get_db():
    if "db" not in g:
        db_path = Path(current_app.config["DATABASE"])
        db_path.parent.mkdir(parents=True, exist_ok=True)
        g.db = sqlite3.connect(db_path)
        g.db.row_factory = sqlite3.Row  # para forçar o sqlite a retornar linhas acessíveis por chave
    return g.db


# fechar o banco de dados
def close_db(error=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


# executar as DDL
@click.command("init-db")
@with_appcontext
def init_db_command():
    # lê o conteúdo do schema.sql
    schema = Path(__file__).with_name("schema.sql").read_text(encoding="utf-8")
    # conecta no db
    db = get_db()
    # executa o conteúdo do schema.sql
    db.executescript(schema)
    db.commit()
    click.echo("Banco de dados inicializado com sucesso.")


def init_app(app):
    app.teardown_appcontext(close_db)
    app.cli.add_command(init_db_command)  # adiciona comando para iniciar o bd pelo CLI