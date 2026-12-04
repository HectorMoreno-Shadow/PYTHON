from servidores import LISTAUNO, SERVIDORES
from apartado2 import buscar_por_id


def cambiar_estado(servidores, identificador, nuevo_estado):
    """Simula un cambio entre 'encendido' y 'apagado'."""
    if nuevo_estado not in ("encendido", "apagado"):
        raise ValueError("Estado de servidor no válido.")

    servidor = buscar_por_id(servidores, identificador)
    if servidor is None:
        raise ValueError("No existe un servidor con ese ID.")

    servidor["estado"] = nuevo_estado


def cambiar_servicio(servidores, identificador, nombre_servicio, nuevo_estado):
    """Simula un cambio entre 'activo' e 'inactivo'."""
    if nuevo_estado not in ("activo", "inactivo"):
        raise ValueError("Estado de servicio no válido.")

    servidor = buscar_por_id(servidores, identificador)
    if servidor is None:
        raise ValueError("No existe un servidor con ese ID.")

    if servidor["estado"] != "encendido":
        raise ValueError("No se puede modificar un servicio si el servidor está apagado.")

    servicios = servidor.get("servicios", {})
    if nombre_servicio not in servicios:
        raise ValueError("El servicio no está registrado en este servidor.")

    servicios[nombre_servicio] = nuevo_estado


if __name__ == "__main__":
    pruebas = [
        ("cambio válido de estado", lambda: cambiar_estado(SERVIDORES, 101, "apagado")),
        ("estado de servidor inválido", lambda: cambiar_estado(SERVIDORES, 101, "suspendido")),
        ("ID inexistente", lambda: cambiar_estado(SERVIDORES, 999, "encendido")),
        ("servicio en servidor apagado", lambda: cambiar_servicio(SERVIDORES, 101, "nginx", "inactivo")),
        ("servicio inexistente", lambda: cambiar_servicio(SERVIDORES, 102, "docker", "activo")),
        ("estado de servicio inválido", lambda: cambiar_servicio(SERVIDORES, 102, "nginx", "pausado")),
    ]

    for descripcion, accion in pruebas:
        try:
            accion()
            print(f"[OK] {descripcion}")
        except ValueError as error:
            print(f"[AVISO - {descripcion}]: {error}")