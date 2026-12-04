from servidores import SERVIDORES
from apartado1 import mostrar_inventario


def mostrar_menu():
    print("\n=== CONSOLA DE INVENTARIO LINUX ===")
    print("1. Ver inventario")
    print("2. Buscar servidor por ID")
    print("3. Filtrar por rol")
    print("4. Resumen de la infraestructura")
    print("5. Ver servicios de un servidor")
    print("6. Cambiar estado de un servidor")
    print("7. Cambiar estado de un servicio")
    print("0. Salir")


def main():
    inventario = SERVIDORES

    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ").strip()

        if opcion == "0":
            print("Saliendo de la consola. Recuerda que los cambios no se conservan tras reiniciar el script.")
            break
        elif opcion == "1":
            mostrar_inventario(inventario)
        else:
            print("Opción no válida o aún no implementada. Inténtalo de nuevo.")


if __name__ == "__main__":
    main()