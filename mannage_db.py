from main import db, app
from modelos import Questao, Usuario, Questionario

# ✅ Função para listar todas as questões
def listarquestoes():
    with app.app_context():
        questoes = Questao.query.all()
        if not questoes:
            print("Não encontramos nada chefe, mas não se preocupe, a culpa não é sua!!")
            return
        
        print('===== Lista de Questões =====')
        for q in questoes:
            print(f"ID: {q.id} | {q.enunciado} | Alternativas: [{q.alter1}, {q.alter2}, {q.alter3}, {q.alter4}] | Correta: {q.altercorrect} | Feedbcak: {q.feddback}")
        print("")

# ✅ Função para listar todos os usuários
def listarcontas():
    with app.app_context():
        usuarios = Usuario.query.all()
        if not usuarios:
            print("Não encontramos nada chefe, mas não se preocupe, a culpa não é sua!!")
            return
        
        print('===== Lista de Usuários =====')
        for u in usuarios:
            print(f"ID: {u.id} | | Email: {u.email} | Tipo: {u.tipo_conta} | Pontos: {u.pontos}")
        print("")

#Funçao para listar questionarios 
def listarquestionarios():
    with app.app_context():
        questionarios = Questionario.query.all()
        if not questionarios:
            print('Não encontramos nada')
            return
        print("==== Lista de Questionarios =====")
        for q in questionarios:
            print(f"ID: {q.id} | Titulo: {q.titulo}")

def verquestoesdeumquestionario(id):
    idq = id
    with app.app_context():
        questionario = Questionario.query.get(idq)
        for q in questionario.questoes:
            print(f"Enunciado: {q.enunciado}")

# ✅ Adicionar nova questão
def adicionarquestoes():
    with app.app_context():
        enunciado = input("Enunciado da questão: ")
        alter1 = input("Alter1: ")
        alter2 = input("Alter2: ")
        alter3 = input("Alter3: ")
        alter4 = input("Alter4: ")
        altercorrect = input("Alternativa correta: ")
        feddback = input("Adicione um feddback para a questao: ")

        nova = Questao(
            enunciado=enunciado,
            alter1=alter1,
            alter2=alter2,
            alter3=alter3,
            alter4=alter4,
            altercorrect=altercorrect,
            feddback=feddback
        )

        db.session.add(nova)
        db.session.commit()
        print("A sua questão foi adicionada com sucesso chefe :)")

# ✅ Remover questão pelo ID
def removerquestao():
    with app.app_context():
        id = input("ID da questão desejada: ")
        questao = Questao.query.get(id)
        if not questao:
            print("Questão não encontrada!")
            return

        db.session.delete(questao)
        db.session.commit()
        print("Tá excluído chefe :)")

# ✅ Mostrar tabelas do banco
def listar_tabelas():
    with app.app_context():
        tabelas = db.metadata.tables.keys()
        if not tabelas:
            print("Nenhuma tabela encontrada no banco!")
            return

        print("===== Tabelas existentes no banco =====")
        for t in tabelas:
            print(f"- {t}")
        print("")

# ✅ Menu principal
def menu():
    while True:
        print("\n===== CONTROLADOR DO BANCO DE DADOS DO LOOPED =====")
        print("1 - Ver questões")
        print("2 - Adicionar nova questão")
        print("3 - Remover questão")
        print("4 - Ver todas as tabelas do banco")
        print("5 - Ver todos os usuários")
        print("6 - Ver todos os questionarios")
        print("7 - Ver questao de um questionario")
        print("8 - Sair")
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
        elif r == "6":
            listarquestionarios()
        elif r =="7":
            rr = int(input("Digite o ID do questionario desejado: "))
            verquestoesdeumquestionario(rr)
        elif r == "8":
            break
        else:
            print("VAMOS LÁ CARA, O QUE ESTAVA PENSANDO?")

if __name__ == "__main__":
    menu()
