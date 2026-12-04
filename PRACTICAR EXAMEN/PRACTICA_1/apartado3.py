from servidores import LISTAUNO, SERVIDORES
from apartado1 import mostrar_inventario


def filtrar_por_estado(servidores, estado):
    """Devuelve una lista con los servidores del estado indicado."""
    coincidencias = []
    for servidor in servidores:
        if servidor["estado"] == estado:
            coincidencias.append(servidor)
    return coincidencias


def filtrar_por_rol(servidores, rol):
    """Devuelve una lista con los servidores del rol indicado."""
    coincidencias = []
    for servidor in servidores:
        if servidor["rol"] == rol:
            coincidencias.append(servidor)
    return coincidencias


if __name__ == "__main__":
    servidores_encendidos = filtrar_por_estado(SERVIDORES, "encendido")
    print("--- Servidores encendidos ---")
    mostrar_inventario(servidores_encendidos)

    servidores_web = filtrar_por_rol(SERVIDORES, "web")
    print("--- Servidores con rol web ---")
    mostrar_inventario(servidores_web)

    sin_coincidencias = filtrar_por_estado(SERVIDORES, "inexistente")
    print("--- Sin coincidencias ---")
    mostrar_inventario(sin_coincidencias)