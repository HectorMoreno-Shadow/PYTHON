def pedir_numero():
    numero = int(input("Introduce un número entre 1 y 10: "))
    while not (1 <= numero <= 10):
        numero = int(input("Valor no válido. Introduce un número entre 1 y 10: "))
    return numero


resultado = pedir_numero()
print("Número válido:", resultado)