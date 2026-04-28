import os

def recupera_imagem(id, upload_path):
    """Verifica se a imagem existe, se não, retorna um padrão."""
    nome_arquivo = f'capa{id}.jpg'
    caminho = os.path.join(upload_path, nome_arquivo)
    
    if os.path.exists(caminho):
        return nome_arquivo
    
    return 'capa_padrao.jpg' # Você pode criar uma imagem 'capa_padrao.jpg' na sua pasta static

def deleta_arquivo(id, upload_path):
    """Deleta o arquivo da capa se ele existir."""
    nome_arquivo = f'capa{id}.jpg'
    caminho = os.path.join(upload_path, nome_arquivo)
    
    if os.path.exists(caminho):
        os.remove(caminho)