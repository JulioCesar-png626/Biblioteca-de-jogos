from app import db # Correto!

class Jogos(db.Model):
    __tablename__ = "jogos"
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nome = db.Column(db.String(50), nullable=False)
    categoria = db.Column(db.String(40), nullable=False)
    console = db.Column(db.String(20), nullable=False)
    descricao = db.Column(db.Text) 
    url_capa = db.Column(db.String(255)) 

class Usuarios(db.Model):
    __tablename__ = "usuarios"
    nickname = db.Column(db.String(20), primary_key=True) 
    nome = db.Column(db.String(50), nullable=False)
    senha = db.Column(db.String(100), nullable=False)

# Adicione essa linha no seu model de Jogos
favorito = db.Column(db.Boolean, default=False)