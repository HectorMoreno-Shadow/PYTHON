from servidores import LISTAUNO, SERVIDORES
from apartado1 import mostrar_inventario


def buscar_por_id(servidores, identificador):
    """Devuelve el diccionario correspondiente o None si no existe."""

    for servidor in servidores:
        if servidor["id"] == identificador:
            return servidor
    return None


resultado = buscar_por_id(SERVIDORES, 107)

if resultado is not None:
    mostrar_inventario([resultado])
else:
    print("No se ha encontrado ningún servidor con ese ID.")


