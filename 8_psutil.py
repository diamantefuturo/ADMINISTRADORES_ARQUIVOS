import psutil

def monitorar_sistema():
    # Uso de CPU por núcleo
    cpu = psutil.cpu_percent(interval=1)
    
    # Memória RAM
    memoria = psutil.virtual_memory()
    
    # Disco
    disco = psutil.disk_usage('C:')
    
    print(f"--- STATUS DO SISTEMA ---")
    print(f"CPU: {cpu}%")
    print(f"RAM: {memoria.percent}% (Disponível: {memoria.available / (1024**3):.2f} GB)")
    print(f"Disco: {disco.percent}% ocupado")

if __name__ == "__main__":
    monitorar_sistema()