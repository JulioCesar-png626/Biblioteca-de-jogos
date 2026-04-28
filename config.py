from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)

# 1. DEFINIÇÃO DAS CONFIGURAÇÕES
app.config['SECRET_KEY'] = 'alura'
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+mysqlconnector://root:admin@localhost/jogoteca'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# --- AQUI ESTAVA O ERRO: Adicione o 'app.config' na frente ---
app.config['UPLOAD_PATH'] = os.path.dirname(os.path.abspath(__file__)) + '/static/uploads'

# 2. INICIALIZAÇÃO DO BANCO
db = SQLAlchemy(app)

# 3. IMPORT DAS VIEWS
from views import *

if __name__ == '__main__':
    app.run(debug=True)