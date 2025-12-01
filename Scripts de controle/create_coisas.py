import sqlite3

DB_NAME = "instance/looped_local.db"
def conectar():
    return sqlite3.connect(DB_NAME)

conn = conectar()
cursor = conn.cursor()

cursor.execute("""ALTER TABLE usuarios ADD COLUMN pontos INTEGER DEFAULT 0""")
conn.commit()
conn.close()
