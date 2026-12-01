servicios = ["ssh", "http", "https"]

try:
    posicion = int(input("Dime una posicion de la lista: "))
    print("Posicion del servicio es: ", servicios[posicion])
except ValueError:
    print("Debes introducir un número entero.")
except IndexError:
    print("La posición está fuera del rango de la lista.")