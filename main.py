import os, random
from flask import Flask, jsonify, request
from werkzeug.security import generate_password_hash, check_password_hash
from flask_cors import CORS
from flask import render_template
from flask_sqlalchemy import SQLAlchemy
from modelos import Usuario, Questao, Questionario, QuestaoQuestionario
from extencoes import db
from flask import session
import logging

app = Flask(__name__, template_folder="frontend", static_folder="statics")
CORS(app)

app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get('DATABASE_URL', 'sqlite:///looped_local.db')
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

print("BANCO USADO:", os.path.abspath("looped_local.db"))

app.secret_key = os.environ.get("SECRET_KEY", os.urandom(32))

#Funçao que pega as questoes 
def get_random_questao():
    todas = Questao.query.all()
    questao = random.choice(todas)
    return {
        "id": questao.id,
        "enunciado": questao.enunciado,
        "alternativas": {
            "alter1": questao.alter1,
            "alter2": questao.alter2,
            "alter3": questao.alter3,
            "alter4": questao.alter4
        },
        "altercorrect": questao.altercorrect,
        "feedback": questao.feddback
    }

#Acesso das paginas
@app.route('/')
def casa():
    return render_template('login.html')

@app.route('/index.html')
def menu():
    return render_template('index.html')

@app.route('/licoes_screen.html')
def licoes():
    return render_template('licoes_screen.html')

@app.route('/create_cont.html')
def creates():
    return render_template('create_cont.html')

@app.route('/criador.html')
def profsc():
    return render_template('criador.html')

@app.route('/adm.html')
def admscr():
    return render_template('adm.html')


#meche com o banco de dados 
@app.route('/questao')
def retornar_questao():
    return jsonify(get_random_questao())


@app.route('/criarconta', methods=['POST'])
def adicionarconta():
    data = request.json
    email = data.get("email")
    senha = data.get("senha")
    tipo_conta = data.get("tipo", "normal")  

    if not email or not senha:
        return jsonify({"erro": "Preencha todos os campos"}), 400

    senha_h = generate_password_hash(senha)

    try:
        novo_usuario = Usuario(email=email, senha_h=senha_h, tipo_conta=tipo_conta)
        db.session.add(novo_usuario)
        db.session.commit()
        return jsonify({"mensagem": "Conta criada com sucesso!"}), 201
    except Exception as e:
        print(e)
        return jsonify({"erro": "Email já cadastrado ou erro no servidor"}), 400


@app.route('/login', methods=['POST'])
def fazerlogin():
    data = request.json
    email = data.get("email")
    senha = data.get("senha")

    if not email or not senha:
        return jsonify({"erro": "Email e senha obrigatórios"}), 400

    usuario = Usuario.query.filter_by(email=email).first()
    if not usuario or not check_password_hash(usuario.senha_h, senha):
        return jsonify({"erro": "Email ou senha incorretos"}), 401

    #Salva a sessao do usuario atual 
    session["user_id"] = usuario.id

    return jsonify({"mensagem": "Login realizado com sucesso", "login": usuario.email, "tipo_conta": usuario.tipo_conta})

#Funçoes de ADM
@app.route("/api/questoes")
def api_questoes():
    questoes = Questao.query.all()
    data = [{
        "id": q.id,
        "enunciado": q.enunciado,
        "alter1": q.alter1,
        "alter2": q.alter2,
        "alter3": q.alter3,
        "alter4": q.alter4,
        "correta": q.altercorrect
    } for q in questoes]

    return data

@app.route("/api/usuarios")
def api_usuarios():
    usuarios = Usuario.query.all()
    data = [{
        "id": u.id,
        "email": u.email,
        "tipo": u.tipo_conta
    } for u in usuarios]

    return data

@app.route("/add_questao", methods=["POST"])
def add_questao():
    data = request.get_json()

    campos = ["enunciado", "alter1", "alter2", "alter3", "alter4", "altercorrect", "feddback"]
    for c in campos:
        if c not in data or data[c].strip() == "":
            return jsonify({"status": "erro", "msg": f"Campo '{c}' vazio."})

    nova = Questao(
        enunciado=data["enunciado"],
        alter1=data["alter1"],
        alter2=data["alter2"],
        alter3=data["alter3"],
        alter4=data["alter4"],
        altercorrect=data["altercorrect"],
        feddback=data["feddback"]
    )

    db.session.add(nova)
    db.session.commit()

    return jsonify({"status": "ok", "msg": "Questão adicionada."})

@app.route('/rank')
def carregar_ranking():

    top3 = Usuario.query.order_by(Usuario.pontos.desc()).limit(3).all()

    resultado = [
        {"email": u.email, "pontos": u.pontos}
        for u in top3
    ]
    return jsonify(resultado)

@app.route('/addpontos', methods=['POST'])
def adicionarpontos():
    if "user_id" not in session:
        return jsonify({"erro": "Usuário não logado"}), 401

    data = request.json
    pontos = data.get("pontos")

    if pontos is None:
        return jsonify({"erro": "Informe quantos pontos adicionar"}), 400

    usuario = Usuario.query.get(session["user_id"])

    if not usuario:
        return jsonify({"erro": "Usuário não encontrado"}), 404

    usuario.pontos += int(pontos)
    db.session.commit()

    return jsonify({
        "mensagem": "Pontos adicionados com sucesso!",
        "pontos_totais": usuario.pontos
    })

@app.route("/add_questionario", methods=["POST"])
def add_questionario():
    # verifica login
    if "user_id" not in session:
        return jsonify({"erro": "Usuário não logado"}), 401

    usuario = Usuario.query.get(session["user_id"])

    # só professor pode criar
    if not usuario or usuario.tipo_conta != "professor":
        return jsonify({"erro": "Apenas professores podem criar questionários"}), 403

    data = request.get_json()
    titulo = data.get("titulo", "").strip()

    if not titulo:
        return jsonify({"erro": "Título do questionário é obrigatório"}), 400

    novo = Questionario(
        titulo=titulo,
        criador_id=usuario.id
    )

    db.session.add(novo)
    db.session.commit()

    return jsonify({
        "status": "ok",
        "msg": "Questionário criado com sucesso",
        "questionario_id": novo.id
    })


@app.route("/add_questaoper", methods=["POST"])
def adicionarquestoespersonalizadas():
    data = request.get_json()

    campos = ["enunciado", "alter1", "alter2", "alter3", "alter4", "altercorrect", "feddback", "idquestt"]
    for c in campos:
        if c not in data or data[c].strip() == "":
            return jsonify({"status": "erro", "msg": f"Campo '{c}' vazio."})

    nova = QuestaoQuestionario(
        questionario_id=data["idquestt"],
        enunciado=data["enunciado"],
        alter1=data["alter1"],
        alter2=data["alter2"],
        alter3=data["alter3"],
        alter4=data["alter4"],
        correta=data["altercorrect"],
        feedback=data["feddback"]
    )

    db.session.add(nova)
    db.session.commit()

    return jsonify({"status": "ok", "msg": "Questão adicionada."})

#ATENÇAO !!!! A LINHA A BAIXO SO DEVE SER DESCOMENTADA CASO O BANCO DE DADOS QUE ESTA ONLINE SEJA APAGADO

with app.app_context():
   db.create_all()


if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)
