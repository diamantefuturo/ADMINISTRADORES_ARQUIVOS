import sqlite3

def gerenciar_banco():
    # Conexão (cria o arquivo se não existir)
    conn = sqlite3.connect('base_dados.db')
    cursor = conn.cursor()
    
    # Criar tabela
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS acessos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario TEXT NOT NULL,
            data_hora DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Inserir dado
    cursor.execute("INSERT INTO acessos (usuario) VALUES (?)", ('Admin_NeoKortex',))
    conn.commit()
    
    # Consultar
    cursor.execute("SELECT * FROM acessos")
    for linha in cursor.fetchall():
        print(linha)
    
    conn.close()

if __name__ == "__main__":
    gerenciar_banco()