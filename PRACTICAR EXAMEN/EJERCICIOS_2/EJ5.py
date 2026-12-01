print("1. Crear usuario")
print("2. Eliminar usuario")
print("3. Salir")

opcion = int(input("Seleccione una opción: "))

match opcion:
    case 1:
        print("Ha seleccionado crear usuario")
    case 2:
        print("Ha seleccionado eliminar usuario")
    case 3:
        print("Ha seleccionado salir")
    case _:
        print("No ha seleccionado ninguna opción")