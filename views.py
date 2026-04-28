from flask import render_template, request, redirect, url_for, session, flash, jsonify
import os  # <--- É AQUI QUE ELE PRECISA ESTAR
import time
import random
from app import app, db
from models import Jogos, Usuarios
from helpers import recupera_imagem, deleta_arquivo 
from forms import FormularioJogo

# ... resto do código ...

# --- ROTAS DE JOGOS ---


@app.route('/')
def inicio():

    # 1. Pega todos os jogos para o carrossel (Histórico/Recentes)
    todos = Jogos.query.order_by(Jogos.id.desc()).all()
    recentes = todos[:3] 

    # 2. Verifica se o usuário clicou em algum filtro
    categoria_filtro = request.args.get('categoria')

    # 3. Define a lista de jogos da biblioteca
    if categoria_filtro:
        jogos = Jogos.query.filter_by(categoria=categoria_filtro).all()
    else:
        jogos = todos

    return render_template('inicio.html', recentes=recentes, jogos=jogos)

@app.route("/novo")
def novo():
    if 'usuario_logado' not in session or session['usuario_logado'] == None:
        return redirect(url_for('login', next=url_for('novo')))
    return render_template("novo.html", titulo="Novo Jogo")

@app.route('/criar', methods=['POST',])
def criar():
    nome = request.form['nome']
    categoria = request.form['categoria']
    console = request.form['console']
    # 1. Capture a descrição que vem do HTML:
    descricao = request.form['descricao']
    
    # 2. Adicione 'descricao=descricao' aqui dentro:
    jogo = Jogos(nome=nome, categoria=categoria, console=console, descricao=descricao)
    db.session.add(jogo)
    db.session.commit()
    
    arquivo = request.files['arquivo']
    upload_path = app.config['UPLOAD_PATH']
    arquivo.save(os.path.join(upload_path, f'capa{jogo.id}.jpg'))
    
    return redirect(url_for('inicio'))
# --- ROTAS DE JOGOS ---

# ... (rotas inicio e novo ficam iguais) ...

@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    jogo = Jogos.query.get_or_404(id)
    form = FormularioJogo(obj=jogo)
    
    # Se o formulário foi enviado e é válido
    if form.validate_on_submit():
        jogo.nome = form.nome.data
        jogo.categoria = form.categoria.data
        jogo.console = form.console.data
        jogo.descricao = form.descricao.data # Agora salva a lore do WTForms
        
        # Salva a imagem se tiver um arquivo novo
        arquivo = request.files.get('arquivo')
        if arquivo and arquivo.filename != '':
            upload_path = app.config['UPLOAD_PATH']
            arquivo.save(os.path.join(upload_path, f'capa{jogo.id}.jpg'))
            
        db.session.commit()
        return redirect(url_for('inicio'))
    
    return render_template('editar.html', form=form, id=id, jogo=jogo)
@app.route('/deletar/<int:id>')
def deletar(id):
    if 'usuario_logado' not in session or session['usuario_logado'] == None:
        return redirect(url_for('login'))
    
    # Limpa a imagem usando o helper antes de deletar o jogo
    deleta_arquivo(id, app.config['UPLOAD_PATH'])
        
    Jogos.query.filter_by(id=id).delete()
    db.session.commit()
    
    flash('Jogo deletado com sucesso!')
    return redirect(url_for('inicio'))


# No seu views.py
@app.route('/jogo/<int:id>')
def detalhes(id):
    # Mude 'Jogo' para 'Jogos'
    jogo = Jogos.query.get_or_404(id) 
    return render_template('detalhes.html', jogo=jogo, titulo=jogo.nome)

# Rota para a tela de Gerenciamento (lista todos os jogos)
@app.route('/gerenciar')
def gerenciar():
    lista = Jogos.query.order_by(Jogos.id).all()
    return render_template('gerenciar.html', titulo='Gerenciar Jogos', jogos=lista)

@app.route('/sortear')
def sortear():
    # Pega todos os jogos do banco de dados
    todos_jogos = Jogos.query.all() # <-- Certifique-se de usar o nome do seu model de jogos aqui
    
    if not todos_jogos:
        flash('Adicione algum jogo primeiro para poder sortear!')
        return redirect(url_for('inicio'))
    
    # Sorteia um jogo da lista
    jogo_escolhido = random.choice(todos_jogos)
    
    # Redireciona para a página de detalhes do jogo sorteado
    return redirect(url_for('detalhes', id=jogo_escolhido.id))


@app.route('/favoritar/<int:id>', methods=['POST'])
def favoritar(id):
    # Aqui você busca o jogo no banco de dados e inverte o estado
    jogo = Jogo.query.get_or_404(id) # Exemplo com SQLAlchemy
    jogo.favorito = not jogo.favorito # Inverte true/false
    db.session.commit() # Salva no banco
    return jsonify({'favorito': jogo.favorito}) # Retorna o novo estado
