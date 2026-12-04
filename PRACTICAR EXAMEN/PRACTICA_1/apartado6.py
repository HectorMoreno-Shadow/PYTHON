from servidores import LISTAUNO, SERVIDORES


def mostrar_servicios(servidor):
    """Muestra los servicios y su estado en un servidor."""
    servicios = servidor.get("servicios", {})

    if not servicios:
        print("  (Sin servicios registrados)")
        return

    for servicio, estado in servicios.items():
        print(f"  - {servicio}: {estado}")


def mostrar_servicios_empresa(servidores):
    """Muestra los servicios y su estado de todos los servidores."""
    if not servidores:
        print("No hay servidores en el inventario.")
        return

    for servidor in servidores:
        print(f"Servidor {servidor['nombre']} (ID: {servidor['id']}):")
        mostrar_servicios(servidor)


def contar_servicios_inactivos(servidores):
    """Cuenta servicios inactivos en servidores encendidos.
    y lo devuelve como resultado"""
    inactivos = 0

    for servidor in servidores:
        if servidor["estado"] == "encendido":
            servicios = servidor.get("servicios", {})
            for estado in servicios.values():
                if estado == "inactivo":
                    inactivos += 1

    return inactivos


if __name__ == "__main__":
    mostrar_servicios_empresa(SERVIDORES)
    total_inactivos = contar_servicios_inactivos(SERVIDORES)
    print(f"\nServicios inactivos en servidores encendidos: {total_inactivos}")