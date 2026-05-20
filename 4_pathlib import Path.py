from pathlib import Path

def manipular_caminhos():
    # Forma moderna e orientada a objetos de lidar com caminhos
    caminho = Path("dados/relatorios/vendas.txt")
    
    print(f"Nome do arquivo: {caminho.name}")
    print(f"Sufixo: {caminho.suffix}")
    print(f"Pasta pai: {caminho.parent}")
    
    # Criar diretórios de forma inteligente
    caminho.parent.mkdir(parents=True, exist_ok=True)
    
    if not caminho.exists():
        caminho.write_text("Log de sistema inicializado.", encoding='utf-8')

if __name__ == "__main__":
    manipular_caminhos()