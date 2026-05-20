import os

def gerenciar_diretorios():
    pasta_teste = "diretorio_teste"
    
    # Criar pasta se não existir
    if not os.path.exists(pasta_teste):
        os.makedirs(pasta_teste)
        print(f"Pasta '{pasta_teste}' criada.")
    
    # Listar variáveis de ambiente sensíveis
    print(f"Sistema Operacional: {os.name}")
    print(f"Diretório Atual: {os.getcwd()}")
    
    # Renomear (exemplo comentado para segurança)
    # os.rename('antigo.txt', 'novo.txt')

if __name__ == "__main__":
    gerenciar_diretorios()