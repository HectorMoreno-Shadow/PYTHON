# APARTADO 1

from servidores import LISTAUNO, SERVIDORES

def mostrar_inventario(servidores):
    """Muestra la información básica de los servidores recibidos."""
    if not servidores:
        print("No hay servidores en el inventario.")
        return

    print(f"{'ID':<5} {'NOMBRE':<13} {'ROL':<16} {'ESTADO':<11} {'CPU':<5} {'RAM':<5}")
    print("-" * 65)

    for servidor in servidores:
        print(
            f"{servidor['id']:<5} "
            f"{servidor['nombre']:<13} "
            f"{servidor['rol']:<16} "
            f"{servidor['estado']:<11} "
            f"{servidor['cpu']}%{'':<1} "
            f"{servidor['ram']}%"
        )
mostrar_inventario(SERVIDORES)
