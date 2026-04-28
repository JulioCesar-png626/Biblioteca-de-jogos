from flask import session, redirect, url_for, flash, render_template, request
from app import app, db
from models import Usuarios  # Você precisa importar seu modelo de usuário aqui!

@app.route("/login")
def login():
    proxima = request.args.get("next")
    return render_template("login.html", proxima=proxima)

@app.route("/autenticar", methods=["POST"])
def autenticar():
    usuario_input = request.form["usuario"]
    senha_input = request.form["senha"]
    usuario = Usuarios.query.filter_by(nickname=usuario_input).first()

    if usuario and senha_input == usuario.senha:
        session["usuario_logado"] = usuario.nickname
        flash(usuario.nickname + " logado com sucesso!")
        
        # Pega a página de destino (next) do campo hidden
        proxima_pagina = request.form.get("proxima")
        
        # Se proxima_pagina for 'None' ou vazia, vai para o inicio
        if proxima_pagina and proxima_pagina != 'None':
            return redirect(proxima_pagina)
        else:
            return redirect(url_for("inicio"))
    
    flash("Usuário ou senha inválidos")
    return redirect(url_for("login"))

@app.route("/logout")
def logout():
    session["usuario_logado"] = None
    flash("Logout realizado com sucesso!")
    return redirect(url_for("inicio"))