import glob
import os

def listar_arquivos_projeto(extensao="py"):
    # Busca recursiva por arquivos de uma extensão específica
    padrao = f"**/*.{extensao}"
    arquivos = glob.glob(padrao, recursive=True)
    
    print(f"Encontrados {len(arquivos)} arquivos .{extensao}:")
    for arq in arquivos:
        tamanho = os.path.getsize(arq)
        print(f"- {arq} ({tamanho} bytes)")

if __name__ == "__main__":
    listar_arquivos_projeto("py")  # Altere para a extensão desejada, ex: "py", "md", etc.