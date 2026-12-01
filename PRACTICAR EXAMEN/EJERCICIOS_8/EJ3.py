import os

try:
    nombre_dir = input("Dime el nombre de la carpeta: ")

    os.mkdir(nombre_dir)

except FileExistsError:
    print("El directorio ya existe")
except PermissionError:
    print("No tiene permisos")