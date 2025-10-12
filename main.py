import os, random
from flask import Flask, jsonify, request
from werkzeug.security import generate_password_hash, check_password_hash
from flask_cors import CORS
from flask import render_template
from flask_sqlalchemy import SQLAlchemy
from modelos import Usuario, Questao
from extencoes import db
import logging

app = Flask(__name__, template_folder="frontend", static_folder="statics")
CORS(app)

app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get('DATABASE_URL')
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

logging.basicConfig(level=logging.INFO)

with app.app_context():
    try:
        with db.engine.connect() as conn:
            conn.execute("SELECT 1")  # Teste de conexão
        logging.info("✅ Conexão com o banco funcionando!")
    except Exception as e:
        logging.error("❌ Erro ao conectar no banco: %s", e)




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
        "altercorrect": questao.altercorrect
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

@app.route('/index_prof.html')
def profsc():
    return render_template('index_prof.html')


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

    return jsonify({"mensagem": "Login realizado com sucesso", "login": usuario.email, "tipo_conta": usuario.tipo_conta})


if __name__ == "__main__":
    app.run(debug=True)
