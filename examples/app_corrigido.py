"""Versao corrigida do exemplo de laboratorio com consulta parametrizada.

Nota: em producao, senhas tambem devem ser armazenadas com hash seguro (ex.: Argon2/bcrypt).
"""

import sqlite3


def criar_banco():
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
    cur.execute("INSERT INTO usuarios VALUES ('admin', 'senha_lab_123')")
    conn.commit()
    return conn


def login_seguro(conn, usuario, senha):
    cur = conn.cursor()
    # Corrigido: parametros separados impedem alterar a estrutura do SQL
    query = "SELECT usuario FROM usuarios WHERE usuario = ? AND senha = ?"
    cur.execute(query, (usuario, senha))
    return cur.fetchone()


if __name__ == "__main__":
    conexao = criar_banco()
    print("Login valido:", login_seguro(conexao, "admin", "senha_lab_123"))
