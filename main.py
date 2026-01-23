import os, random
from flask import Flask, jsonify, request
from werkzeug.security import generate_password_hash, check_password_hash
from flask_cors import CORS
from flask import render_template
from flask_sqlalchemy import SQLAlchemy
from modelos import Usuario, Questao, Questionario, QuestaoQuestionario, RespostaQuestionario
from extencoes import db
from flask import session
import logging

app = Flask(__name__, template_folder="frontend", static_folder="statics")

app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get('DATABASE_URL', 'sqlite:///looped_local.db')
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

app.secret_key = os.environ.get("SECRET_KEY", os.urandom(32))

#Acesso das paginas
@app.route('/')
def casa():
    return render_template('login.html')

@app.route('/index.html')
def menu():
    if "user_id" not in session:
        return jsonify({"status": "erro", "msg": "Usuario não logado"}), 401
    return render_template('index.html')

@app.route("/licoesquest.html")
def tela_questoes():
    return render_template("licoesquest.html")

@app.route('/materiais.html')
def materiais():
    return render_template('materiais.html')

@app.route('/licoes_screen.html')
def licoes():
    return render_template('licoes_screen.html')

@app.route('/licoesmenu.html')
def licoesmenu():
    return render_template('licoesmenu.html')

@app.route('/create_cont.html')
def creates():
    return render_template('create_cont.html')

@app.route('/criador.html')
def profsc():
    return render_template('criador.html')

@app.route('/adm.html')
def admscr():
    #Adicionar uma verificaçao de segurança aqui 
    return render_template('adm.html')

@app.route('/estudos.html')
def  estudo():
    return render_template("estudos.html")

#meche com o banco de dados 
@app.route('/questao')
def retornar_questao():
    pass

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

@app.route("/getuser", methods=["GET"])
def getuser():
    if "user_id" not in session:
        return jsonify({"status": "erro", "msg": "usuario não logado"})
    
    userid = session["user_id"]
    user = Usuario.query.get(userid)

    return jsonify({"status": "ok", "email": user.email, "pontos": user.pontos})

@app.route('/rank')
def carregar_ranking():

    top3 = Usuario.query.filter_by(tipo_conta="normal").order_by(Usuario.pontos.desc()).limit(3).all()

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
        criador_id=usuario.id,
        tipo="professor"
    )

    db.session.add(novo)
    db.session.commit()

    return jsonify({
        "status": "ok",
        "msg": "Questionário criado com sucesso",
        "questionario_id": novo.id
    })

@app.route("/mostrarquestionarios", methods=["GET"])
def getquestoes():
    questionarios = Questionario.query.filter_by(tipo="professor").all()
    data = [{
        "id": q.id,
        "titulo": q.titulo,
        "criador_id": q.criador_id
    } for q in questionarios]

    return jsonify(data)

#Pega apenas questionarios oficiais
@app.route("/mostrarquestionariosoficiais", methods=["GET"])
def getquestoesof():
    questionarios = Questionario.query.filter_by(tipo="modulo").all()
    data = [{
        "id": q.id,
        "titulo": q.titulo,
        "criador_id": q.criador_id
    } for q in questionarios]

    return jsonify(data)

#Endpoint para questionarios oficiais
@app.route("/add_questionarioof", methods=["POST"])
def add_questionarioof():

    data = request.get_json()
    titulo = data.get("titulo", "").strip()

    if not titulo:
        return jsonify({"erro": "Título do questionário é obrigatório"}), 400

    novo = Questionario(
        titulo=titulo,
        criador_id=0,
        tipo="modulo"
    )

    db.session.add(novo)
    db.session.commit()

    return jsonify({
        "status": "ok",
        "msg": "Questionário criado com sucesso",
        "questionario_id": novo.id
    })

#Pega apenas questionarios de id especifico de seu criador
@app.route("/mostrarmeusquestionarios", methods=["GET"])
def getmyquestoes():
    if "user_id" not in session:
        return jsonify({"erro": "Usuário não logado"}), 401
    
    user_id = session["user_id"]

    questionarios = Questionario.query.filter_by(criador_id = user_id).all()
    data = [{
        "id": q.id,
        "titulo": q.titulo,
        "criador_id": q.criador_id
    } for q in questionarios]

    return jsonify(data)

@app.route("/add_questaoper", methods=["POST"])
def adicionarquestoespersonalizadas():
    #Colocar uma camada de segurança aqui depois 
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

    return jsonify({"status": "ok", "msg": "Questão adicionada.", "questaoID": nova.id})

@app.route("/questionario/<int:id>/questoes")
def questoes_do_questionario(id):
    questoes = QuestaoQuestionario.query.filter_by(questionario_id=id).all()
    questao = random.choice(questoes)
    return {
        "id": questao.id,
        "enunciado": questao.enunciado,
        "alternativas": {
            "alter1": questao.alter1,
            "alter2": questao.alter2,
            "alter3": questao.alter3,
            "alter4": questao.alter4
        },
        "altercorrect": questao.correta,
        "feedback": questao.feedback
    }

@app.route("/questionario/<int:id>/total")
def total_questoes(id):
    total = QuestaoQuestionario.query.filter_by(questionario_id=id).count()
    return {"total": total}

@app.route("/finalizar_questionario", methods=["POST"])
def finalizarquestionario():
    if "user_id" not in session:
        return jsonify({"erro": "Usuario não logado"}), 401

    data = request.get_json()
    questionario_id = data.get("questionario_id")
    pontuacao = data.get("pontuacao")
    usuario_id = session["user_id"]

    resposta = RespostaQuestionario(
        questionario_id=questionario_id,
        usuario_id = usuario_id,
        pontuacao=pontuacao
    )

    db.session.add(resposta)
    db.session.commit()

    return jsonify({"status": "ok", "msg": "sua resposta foi registrada"})

@app.route("/professor/questionario/<int:questionario_id>/resultados")
def resultados_questionario(questionario_id):
    
    if "user_id" not in session:
        return jsonify({"erro": "Usuário não logado"}), 401

    professor = Usuario.query.get(session["user_id"])

    if professor.tipo_conta != "professor":
        return jsonify({"erro": "Acesso negado"}), 403

    questionario = Questionario.query.filter_by(
        id=questionario_id,
        criador_id=professor.id
    ).first()

    if not questionario:
        return jsonify({"erro": "Questionário não encontrado"}), 404

    respostas = RespostaQuestionario.query.filter_by(
        questionario_id=questionario_id
    ).all()

    resultado = []

    for r in respostas:
        usuario = Usuario.query.get(r.usuario_id)
        resultado.append({
            "email": usuario.email,
            "pontuacao": r.pontuacao
        })

    return jsonify({
        "questionario": questionario.titulo,
        "resultados": resultado
    })

@app.route("/removerquest", methods=["POST"])
def removequest():

    data = request.get_json()
    questionario_id = data.get("questionario_id")

    if not questionario_id:
        return jsonify({"erro": "ID do questionário é obrigatório"}), 400
    
    questionario = Questionario.query.get(questionario_id)

    if not questionario:
        return jsonify({"erro": "Questionário não encontrado"}), 404

    RespostaQuestionario.query.filter_by(questionario_id=questionario_id).delete()

    QuestaoQuestionario.query.filter_by(questionario_id=questionario_id).delete()

    db.session.delete(questionario)
    db.session.commit()

    return jsonify({
        "status": "ok",
        "msg": "Questionário removido com sucesso"
    })

@app.route("/remoquestao", methods=["POST"])
def removerquestao():
    data = request.get_json()
    questaoid = data.get("questaoID")

    if not questaoid:
        return jsonify({"status": "erro", "msg": "Sem id de questao"})
    
    QuestaoQuestionario.query.filter_by(id = questaoid).delete()
    db.session.commit()

    return jsonify({"status": "ok"})


@app.route("/init_db")
def init_db():
    db.create_all()
    return "Banco criado!"


if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)
