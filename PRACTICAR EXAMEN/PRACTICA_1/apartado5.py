from servidores import LISTAUNO, SERVIDORES
from apartado3 import filtrar_por_estado


def calcular_resumen(servidores):
    """Devuelve un diccionario con las estadísticas globales."""
    total = len(servidores)
    servidores_encendidos = filtrar_por_estado(servidores, "encendido")
    encendidos = len(servidores_encendidos)
    apagados = len(filtrar_por_estado(servidores, "apagado"))

    if total == 0:
        disponibilidad = 0.0
    else:
        disponibilidad = (encendidos / total) * 100

    if encendidos == 0:
        cpu_media = 0.0
        ram_media = 0.0
    else:
        suma_cpu = 0
        suma_ram = 0
        for servidor in servidores_encendidos:
            suma_cpu += servidor["cpu"]
            suma_ram += servidor["ram"]
        cpu_media = suma_cpu / encendidos
        ram_media = suma_ram / encendidos

    return {
        "total": total,
        "encendidos": encendidos,
        "apagados": apagados,
        "disponibilidad": disponibilidad,
        "cpu_media": cpu_media,
        "ram_media": ram_media,
    }


def mostrar_resumen(servidores):
    """Presenta las estadísticas de forma legible."""
    resumen = calcular_resumen(servidores)

    print(f"Total: {resumen['total']}")
    print(f"Encendidos: {resumen['encendidos']}")
    print(f"Apagados: {resumen['apagados']}")
    print(f"Disponibilidad: {resumen['disponibilidad']:.2f}%")
    print(f"CPU media (encendidos): {resumen['cpu_media']:.2f}%")
    print(f"RAM media (encendidos): {resumen['ram_media']:.2f}%")


if __name__ == "__main__":
    mostrar_resumen(SERVIDORES)
    print("--- Sin encendidos / lista vacía ---")
    mostrar_resumen([])