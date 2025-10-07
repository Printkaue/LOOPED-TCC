import sqlite3, os, random
from flask import Flask, jsonify, request
from werkzeug.security import generate_password_hash, check_password_hash
from flask_cors import CORS
from flask import render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__, template_folder="frontend", static_folder="statics")
CORS(app)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "looped.db")



def get_random_questao():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM questoes")
    todas = cursor.fetchall()
    conn.close()

    questao = random.choice(todas)
    return {
        "id": questao[0],
        "enunciado": questao[1],
        "alternativas": {
            "alter1": questao[2],
            "alter2": questao[3],
            "alter3": questao[4],
            "alter4": questao[5]
        },
        "altercorrect": questao[6]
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

    if not email or not senha or not tipo_conta:
        return jsonify({"erro": "Preencha todos os campos"}), 400

    senha_h = generate_password_hash(senha)

    print("DEBUG:", data)
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO usuarios (email, senha_h, tipo_conta) VALUES (?, ?, ?)",
            (email, senha_h, tipo_conta)
        )
        conn.commit()
        conn.close()
        return jsonify({"mensagem": "Conta criada com sucesso!"}), 201
    except sqlite3.IntegrityError:
        return jsonify({"erro": "Email já cadastrado"}), 400
    except Exception as e:
        print(e)
        return jsonify({"erro": "CONTA NAO FOI CRIADA"}), 500


@app.route('/login', methods=['POST']) 
def fazerlogin():
    data = request.json
    email = data.get("email")
    senha = data.get("senha")

    if not email or not senha:
        print("esta faltando algo...")

    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT senha_h, tipo_conta FROM usuarios WHERE email = ?", (email,))
        resultado = cursor.fetchone()
        conn.close()

        senha_h, tipo_conta = resultado

        if not resultado:
            return jsonify({"erro": "Email ou senha incorretos"}), 401

        if check_password_hash(senha_h, senha):
            return jsonify({"mensagem": "login realizado com sucesso", "login": email, "tipo_conta": tipo_conta})
        else:
            return jsonify({"mensagem": "senha ou email incorretos"}), 401
        
    except Exception as e:
        print(e)
        return jsonify({"erro": "Erro no servidor"}), 500

if __name__ == "__main__":
    app.run(debug=True)
