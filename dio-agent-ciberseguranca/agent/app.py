import sqlite3

def fazer_login(usuario,senha):
    conexao = sqlite3.connect('banco_de_dados.db')
    cursor = conexao.cursor()

    query = f"SELECT * FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"

    cursor.execute(query)
    resultado = cursor.fetchone()
    conexao.close()

    if resultado:
        return "acesso permitido!"
    else:
        return "acesso negado!"
    
