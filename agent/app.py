import sqlite3

def fazer_login(usuario: str, senha: str) -> str:
    conexao = sqlite3.connect("banco_de_dados.db")
    try:
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT 1 FROM usuarios "
            "WHERE username = ? AND password = ? LIMIT 1",
            (usuario, senha),
        )
        autenticado = cursor.fetchone() is not None
    finally:
        conexao.close()

    return "Acesso Permitido!" if autenticado else "Acesso Negado."

