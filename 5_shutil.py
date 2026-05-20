import shutil
import os

def operacoes_arquivo():
    origem = 'backup_origem.txt'
    destino = 'backup_destino.txt'
    
    # Garantir que a origem existe para o exemplo
    if not os.path.exists(origem):
        with open(origem, 'w') as f: f.write("Dados de backup")

    # Copiar arquivo preservando metadados
    shutil.copy2(origem, destino)
    print(f"Arquivo copiado para {destino}")
    
    # Exemplo de compactação de pasta inteira
    # shutil.make_archive('projeto_backup', 'zip', 'venv')

if __name__ == "__main__":
    operacoes_arquivo()