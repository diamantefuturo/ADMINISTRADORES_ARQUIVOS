import csv

def processar_dados_csv(input_path, output_path):
    # Criando dados de exemplo
    dados = [
        ['Nome', 'Setor', 'Status'],
        ['Alice', 'Segurança', 'Ativo'],
        ['Bruno', 'Varejo', 'Inativo']
    ]
    
    # Escrita com tratamento de encoding e newline
    with open(input_path, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file, delimiter=';')
        writer.writerows(dados)
    
    # Leitura e processamento
    with open(input_path, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file, delimiter=';')
        for row in reader:
            print(f"Processando: {row['Nome']} -> {row['Setor']}")

if __name__ == "__main__":
    processar_dados_csv('dados_exemplo.csv', 'backup_origem.txt')