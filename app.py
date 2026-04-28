from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
import os 

app = Flask(__name__)

# --- CONFIGURAÇÕES ---
app.config['SECRET_KEY'] = 'o-nome-do-meu-pai-e-marcelo'
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+mysqlconnector://root:admin@localhost/jogoteca'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_PATH'] = os.path.dirname(os.path.abspath(__file__)) + '/static'

# --- INICIALIZAÇÃO ---
db = SQLAlchemy(app)
migrate = Migrate(app, db)

# --- IMPORTAÇÕES (A ordem aqui é vital!) ---
# Colocamos no final para garantir que 'app' e 'db' já existam 
# antes de carregar os arquivos de rotas.
from views import *
from views_user import *

if __name__ == '__main__':
    app.run(debug=True)