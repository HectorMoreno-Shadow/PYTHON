FICHERO = "mi_log.txt"


nombre = input("Dime tu nombre: ")
mensaje = input("Pon un mensaje: ")

try:
    with open(FICHERO, "a") as f:
    contenido = f.write(f"[{nombre}]: {mensaje}\n")
except FileNotFoundError as d:
    print(f"No se encuentra el archivo {FICHERO}")

except Exception as e:
    print(f"Error{e}")
