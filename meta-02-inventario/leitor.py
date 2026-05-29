from rich.console import Console
from rich.table import Table
import json

console = Console()

with open("inventario.json", "r") as f:
    dispositivos = json.load(f)

tabela = Table(title="Inventario de Rede")
tabela.add_column("Hostname")
tabela.add_column("IP")
tabela.add_column("Tipo")
tabela.add_column("Fabricante")
tabela.add_column("Status")

def verificar_dispositivo(dispositivo):
    if dispositivo["ativo"]:
        tabela.add_row(
            dispositivo["hostname"],
            dispositivo["ip"],
            dispositivo["tipo"],
            dispositivo["fabricante"],
            "ativo"
        )
    else:
        tabela.add_row(
            dispositivo["hostname"],
            dispositivo["ip"],
            dispositivo["tipo"],
            dispositivo["fabricante"],
            "inativo"
        )

def verificar_rede(dispositivos):
    for dispositivo in dispositivos:
        verificar_dispositivo(dispositivo)
    console.print(tabela)
    console.print(f"\nTotal verificado: {len(dispositivos)} dispositivos")

verificar_rede(dispositivos)