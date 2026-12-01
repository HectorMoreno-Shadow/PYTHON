while True:  # el uso del break debe ser "cuidadoso..."

    numero = int(input("Introduce un número (0 para terminar): "))
    if numero == 0:
        break
    print("Has introducido:", numero)
    
print("Fin del programa")