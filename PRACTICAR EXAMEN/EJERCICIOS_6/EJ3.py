import os

nombre_dir = input("Dime el nombre del directorio para crear: ")

ruta = f"/tmp/{nombre_dir}"

os.mkdir(ruta)