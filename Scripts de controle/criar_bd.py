import sqlite3, os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "looped_local.db")

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS questoes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    enunciado TEXT NOT NULL,
    alter1 TEXT NOT NULL,
    alter2 TEXT NOT NULL,
    alter3 TEXT NOT NULL,
    alter4 TEXT NOT NULL,
    altercorrect TEXT NOT NULL
)
""")

questoes_iniciais = [
    ("Qual o modelo de linguagem mais comum para POO?", "PHP", "Java", "Ruby", "Lua", "alter2"),
    ("Qual o modelo de linguagem mais comum para POO?", "PHP", "Java", "talvez", "Lua", "alter2")
]

cursor.executemany(""" 
INSERT INTO questoes (enunciado, alter1, alter2, alter3, alter4, altercorrect)
VALUES (?, ?, ?, ?, ?, ?)
""", questoes_iniciais)

conn.commit()

# TESTE
cursor.execute("SELECT * FROM questoes")
for row in cursor.fetchall():
    print(row)

conn.close()
