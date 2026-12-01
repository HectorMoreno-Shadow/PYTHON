servidor = {
    "nombre": "web01",
    "ip": "192.168.1.20",
    "puerto": 80
}

try:
    clave = input("Dime una clave de el diccionario: ")
    print("Clave servidor: ", servidor[clave])
except KeyError:
    print("No existe es clave")