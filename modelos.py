from extencoes import db

class Usuario(db.Model):
    __tablename__ = "usuarios"
    id = db.Column(db.Integer, primary_key = True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    senha_h = db.Column(db.String(200), nullable=False)
    tipo_conta = db.Column(db.String(50), default="normal")
    pontos = db.Column(db.Integer, default=0)

class Questao(db.Model):
    __tablename__ = "questoes"
    id = db.Column(db.Integer, primary_key=True)
    enunciado = db.Column(db.Text, nullable=False)
    alter1 = db.Column(db.Text, nullable=False)
    alter2 = db.Column(db.Text, nullable=False)
    alter3 = db.Column(db.Text, nullable=False)
    alter4 = db.Column(db.Text, nullable=False)
    altercorrect = db.Column(db.String(50), nullable=False)
    feddback = db.Column(db.Text, default="")