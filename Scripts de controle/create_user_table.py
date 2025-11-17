import sqlite3, os

# Caminho do banco no mesmo diretório do main.py
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "looped_local.db")

# Função que garante que a tabela existe
def criar_tabela_usuarios():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            senha_h TEXT NOT NULL,
            tipo_conta TEXT DEFAULT 'normal'
        )
    """)
    conn.commit()
    conn.close()

# Chama a função assim que o app iniciar
criar_tabela_usuarios()
