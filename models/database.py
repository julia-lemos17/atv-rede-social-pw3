
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

# Criando o banco de dados
db = SQLAlchemy()

# Classe Usuario
class Usuario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    senha = db.Column(db.String(255), nullable=False)

    # Relacionamento 1 para N com Post
    posts = db.relationship('Post', backref='autor', lazy=True)


# Classe Post
class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    imagem = db.Column(db.String(255), nullable=False)
    legenda = db.Column(db.String(255), nullable=True)
    data_criacao = db.Column(db.DateTime, default=datetime.utcnow)

    # Chave estrangeira
    usuario_id = db.Column(
        db.Integer,
        db.ForeignKey('usuario.id'),
        nullable=False
    )
