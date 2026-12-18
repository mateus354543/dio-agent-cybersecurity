"""Exemplo de laboratorio local (SQLite em memoria) com SQL Injection.

Uso exclusivo para estudo e validacao com o DIO Agent.
"""

import sqlite3


def criar_banco():
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
    cur.execute("INSERT INTO usuarios VALUES ('admin', 'senha_lab_123')")
    conn.commit()
    return conn


def login_inseguro(conn, usuario, senha):
    cur = conn.cursor()
    # Vulneravel: concatenacao direta da entrada do usuario na consulta SQL
    query = (
        f"SELECT usuario FROM usuarios "
        f"WHERE usuario = '{usuario}' AND senha = '{senha}'"
    )
    cur.execute(query)
    return cur.fetchone()


if __name__ == "__main__":
    conexao = criar_banco()
    print("Login valido:", login_inseguro(conexao, "admin", "senha_lab_123"))
