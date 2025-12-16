import sqlite3

DB_NAME = "instance/looped_local.db"

def conectar():
    return sqlite3.connect(DB_NAME)


# ================================
# LISTAR QUESTÕES
# ================================
def listarquestoes():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT id, enunciado, alter1, alter2, alter3, alter4, altercorrect, feddback FROM questoes")
    questoes = cursor.fetchall()

    conn.close()

    if not questoes:
        print("Não encontramos nada chefe, mas não se preocupe, a culpa não é sua!!")
        return

    print("===== Lista de Questões =====")
    for q in questoes:
        print(f"ID: {q[0]} | {q[1]} | Alternativas: [{q[2]}, {q[3]}, {q[4]}, {q[5]}] | Correta: {q[6]} | Feddback: {q[7]}")
    print("")


# ================================
# LISTAR CONTAS
# ================================
def listarcontas():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT id, email, tipo_conta, pontos FROM usuarios")
    usuarios = cursor.fetchall()

    conn.close()

    if not usuarios:
        print("Não encontramos nada chefe, mas não se preocupe, a culpa não é sua!!")
        return

    print("===== Lista de Usuários =====")
    for u in usuarios:
        print(f"ID: {u[0]} | Email: {u[1]} | Tipo: {u[2]} | Pontos: {u[3]}")
    print("")


# ================================
# ADICIONAR QUESTÃO
# ================================
def adicionarquestoes():
    enunciado = input("Enunciado da questão: ")
    alter1 = input("Alter1: ")
    alter2 = input("Alter2: ")
    alter3 = input("Alter3: ")
    alter4 = input("Alter4: ")
    altercorrect = input("Alternativa correta: ")
    feddback = input("Qual o feedeback de erro dessa questao ?")

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO questoes (enunciado, alter1, alter2, alter3, alter4, altercorrect, feddback)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (enunciado, alter1, alter2, alter3, alter4, altercorrect, feddback))

    conn.commit()
    conn.close()

    print("A sua questão foi adicionada com sucesso chefe :)")


# ================================
# REMOVER QUESTÃO
# ================================
def removerquestao():
    id_q = input("ID da questão desejada: ")

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT id FROM questoes WHERE id = ?", (id_q,))
    existe = cursor.fetchone()

    if not existe:
        print("Questão não encontrada!")
        conn.close()
        return

    cursor.execute("DELETE FROM questoes WHERE id = ?", (id_q,))
    conn.commit()
    conn.close()

    print("Tá excluído chefe :)")


# ================================
# LISTAR TABELAS
# ================================
def listar_tabelas():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tabelas = cursor.fetchall()

    conn.close()

    if not tabelas:
        print("Nenhuma tabela encontrada no banco!")
        return

    print("===== Tabelas existentes no banco =====")
    for t in tabelas:
        print(f"- {t[0]}")
    print("")

#Adicionar  um novo usuario 
def adicionar_novo_usuario():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("")


# ================================
# MENU
# ================================
def menu():
    while True:
        print("\n===== CONTROLADOR DO BANCO DE DADOS DO LOOPED =====")
        print("1 - Ver questões")
        print("2 - Adicionar nova questão")
        print("3 - Remover questão")
        print("4 - Ver todas as tabelas do banco")
        print("5 - Ver todos os usuários")
        print("6 - Adicionar um novo usuário")
        print("7 - Sair")
        r = input(": ")

        if r == "1":
            listarquestoes()
        elif r == "2":
            adicionarquestoes()
        elif r == "3":
            removerquestao()
        elif r == "4":
            listar_tabelas()
        elif r == "5":
            listarcontas()
        elif r == "7":
            break
        else:
            print("VAMOS LÁ CARA, O QUE ESTAVA PENSANDO?")


if __name__ == "__main__":
    menu()
