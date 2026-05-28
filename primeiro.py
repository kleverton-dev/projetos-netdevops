dispositivos = [
    {"nome": "router1", "ip": "192.168.1.1", "tipo": "router", "status": "online"},
    {"nome": "router2", "ip": "192.168.1.2", "tipo": "router", "status": "offline"},
    {"nome": "switch1", "ip": "192.168.1.10", "tipo": "switch", "status": "online"},
    {"nome": "firewall1", "ip": "192.168.1.254", "tipo": "firewall", "status": "offline"},
    {"nome": "firewall2", "ip": "192.168.1.253", "tipo": "firewall", "status": "online"},
]

def verificar_dispositivo(dispositivo):
    if dispositivo["status"] == "online":
        print(f"[OK]   {dispositivo['nome']} | {dispositivo['ip']}")
    else:
        print(f"[ERRO] {dispositivo['nome']} | {dispositivo['ip']} | FORA DO AR")

def verificar_rede(dispositivos):
    print("Iniciando verificação da rede...\n")
    for dispositivo in dispositivos:
        verificar_dispositivo(dispositivo)
    print(f"\nTotal verificado: {len(dispositivos)} dispositivos")

verificar_rede(dispositivos)