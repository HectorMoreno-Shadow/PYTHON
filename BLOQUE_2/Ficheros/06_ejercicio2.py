FICHERO = "config.ini"
contador = 0

try:
    with open(FICHERO, "r") as f:
        for linea in f:
                print(linea)ç
                contador = contador +1



except FileNotFoundError:
    print(f"No se encuentra el archivo {FICHERO}")

except Exception as e:
    print(f"Error{e}")