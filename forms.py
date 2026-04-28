from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from flask_wtf.file import FileField # Importante importar isso!

class FormularioJogo(FlaskForm):
    nome = StringField('Nome do Jogo')
    categoria = StringField('Categoria')
    console = StringField('Console')
    descricao = TextAreaField('Lore / Descrição') # Adicionando a Lore
    arquivo = FileField('Capa')                  # Adicionando o campo de arquivo
    salvar = SubmitField('Salvar Alterações')