import sqlite3

#Esse codigo é uma gambiarra pra mecher no sqlite (banco local) kkkkk
#Eu sei que tem um sofware pra isso mas vamos terminar assim  mesmo

DB_NAME = "instance/looped_local.db"
def conectar():
    return sqlite3.connect(DB_NAME)

conn = conectar()
cursor = conn.cursor()

#Linha que deve ser executada
cursor.execute("""ALTER TABLE questionarios ADD COLUMN tipo NUMBER DEFAULT 'professor'""")

conn.commit()
conn.close()
