import zipfile
import os

def gerenciar_zip(nome_zip='arquivo_setorial.zip'):
    arquivo_para_adicionar = '1_csv.py'
    
    # Criar e adicionar arquivos ao ZIP
    with zipfile.ZipFile(nome_zip, 'w', zipfile.ZIP_DEFLATED) as z:
        if os.path.exists(arquivo_para_adicionar):
            z.write(arquivo_para_adicionar)
            z.comment = b"Backup automatizado do sistema"
        else:
            print(f"Erro: O arquivo {arquivo_para_adicionar} nao foi encontrado.")
    
    # Ler conteúdo do ZIP
    with zipfile.ZipFile(nome_zip, 'r') as z:
        print(f"Conteúdo de {nome_zip}:")
        z.printdir()
        # z.extractall('extraidos/')

if __name__ == "__main__":
    gerenciar_zip()