from servidores import LISTAUNO, SERVIDORES
from apartado3 import filtrar_por_estado


def calcular_resumen(servidores):
    """Devuelve un diccionario con las estadísticas globales."""
    total = len(servidores)
    encendidos = len(filtrar_por_estado(servidores, "encendido"))
    apagados = len(filtrar_por_estado(servidores, "apagado"))

    if total == 0:
        disponibilidad = 0.0
    else:
        disponibilidad = (encendidos / total) * 100

    return {
        "total": total,
        "encendidos": encendidos,
        "apagados": apagados,
        "disponibilidad": disponibilidad,
    }


def mostrar_resumen(servidores):
    """Presenta las estadísticas de forma legible."""
    resumen = calcular_resumen(servidores)

    print(f"Total: {resumen['total']}")
    print(f"Encendidos: {resumen['encendidos']}")
    print(f"Apagados: {resumen['apagados']}")
    print(f"Disponibilidad: {resumen['disponibilidad']:.2f}%")


if __name__ == "__main__":
    mostrar_resumen(SERVIDORES)
    print("--- Lista vacía ---")
    mostrar_resumen([])