import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "looped.db")

#funcao para conectar no banco
def get_conn():
    return sqlite3.connect(DB_PATH)

def listarquestoes():
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM questoes")
    questoes = cursor.fetchall()
    conn.close()

    if not questoes:
        return "Nao encontramos nada chefe, mas nao se preucupe, a culpa nao é sua !!" 
    
    print('lista de questoes')
    for q in questoes:
        print(f"ID: {q[0]} | {q[1]} | Alternativas: [{q[2]}, {q[3]}, {q[4]}, {q[5]}] | Correta: {q[6]}")
    print("")

def listarcontas():
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM usuarios")
    usuarios = cursor.fetchall()
    conn.close()

    if not usuarios:
        return "Nao encontramos nada chefe, mas nao se preucupe, a culpa nao é sua !!" 
    
    print('lista de usuarios')
    for q in usuarios:
        print(f"ID: {q[0]} | {q[1]} |  [{q[2]}, {q[3]} ] |")
    print("")

def listar_tabelas():
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tabelas = cursor.fetchall()
    conn.close()

    if not tabelas:
        print("Nenhuma tabela encontrada no banco!")
        return

    print("===== Tabelas existentes no banco =====")
    for t in tabelas:
        print(f"- {t[0]}")
    print("")


def adicionarquestoes():
    enunciado = input("Enunciado da questao: ")
    alter1 = input("alter1: ")
    alter2 = input("alter2: ")
    alter3 = input("alter3: ")
    alter4 = input("alter4: ")
    altercorrect = input("altercorrect: ")

    conn = get_conn()
    cursor = conn.cursor()

    cursor.execute(""" 
    INSERT INTO questoes (enunciado, alter1, alter2, alter3, alter4, altercorrect)
VALUES (?, ?, ?, ?, ?, ?)
    """, (enunciado, alter1, alter2, alter3, alter4, altercorrect))

    conn.commit()
    conn.close()
    print("A sua quetao foi adicionada com sucesso chefe :)")

def removerquestao():
    id = input("ID da questao desejada: ")
    conn = get_conn()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM questoes WHERE id = ?", (id,))
    print("ta excluido chefe :)")

    conn.commit()
    conn.close()

def menu():
    while True:
        print("=====CONTROLADOR DO BANCO DE DADOS DO LOOPED=====")
        print("")
        print("Para ver as questoes existentes digite: 1")
        print("Para adicionar uma nova questao digite: 2")
        print("Para remover qualuqer questao digite: 3")
        print("para ver todas as tabelas do banco digite 4")
        print("para ver todos os usuarios digite 5")
        print("Para sair digite: 6")
        r = int(input(": "))

        if r == 1:
            listarquestoes()
        elif r == 2:
            adicionarquestoes()
        elif r == 3:
            removerquestao()
        elif r == 4:
            listar_tabelas()
        elif r == 5:
            listarcontas()
        elif r == 6:
            break
        else:
            print("VAMOS LA CARA, O QUE ESTAVA PENSANDO ?")

menu()