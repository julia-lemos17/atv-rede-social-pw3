from flask_sqlalchemy import SQLAlchemy
# Carregando o SQLAlchemy em uma variável
db = SQLAlchemy()

# Criando uma classe para representar a entidade Games no banco
class Post(db.Model):
    # Definindo os atributos (colunas) da tabela
    # Schema
    id = db.Column(db.Integer, primary_key=True)
    filename=db.Column(db.String(255),unique=True,nullable=False)
    legenda = db.Column(db.String(150))
    data_post = db.Column(db.Date)
  
    
    # Inicializando as variáveis na classe (método construtor)
    def __init__(self, filename, legenda,data_post):
        self.filename=filename
        self.legenda = legenda
        self.data_post=data_post
  