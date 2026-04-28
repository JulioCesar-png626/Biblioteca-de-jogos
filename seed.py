from app import app, db
from models import Jogos

def popular_banco():
    jogos_dados = [
        ("Tetris", "Puzzle", "Atari"),
        ("God of War", "Hack n Slash", "PS2"),
        ("Mortal Kombat", "Luta", "PS2"),
        ("Valorant", "FPS", "PC"),
        ("The Legend of Zelda", "Aventura", "Nintendo"),
        ("FIFA 23", "Esporte", "PS5"),
        ("Dark Souls", "RPG", "PS3"),
        ("Minecraft", "Sandbox", "PC"),
        ("The Witcher 3", "RPG", "PC"),
        ("Cyberpunk 2077", "RPG", "PC"),
    ]

    print("--- Começando a popular o banco ---")
    
    with app.app_context():
        for nome, categoria, console in jogos_dados:
            # Aqui estamos usando Jogos (com S) no filtro
            if not Jogos.query.filter_by(nome=nome).first():
                # Aqui estamos criando uma instância de Jogos (com S)
                novo_jogo = Jogos(nome=nome, categoria=categoria, console=console)
                db.session.add(novo_jogo)
                print(f"Adicionado: {nome}")
            else:
                print(f"Já existe: {nome} - pulando...")
        
        db.session.commit()
    print("--- Banco populado com sucesso! ---")

if __name__ == "__main__":
    popular_banco()