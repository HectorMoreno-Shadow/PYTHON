def muestra_servidor(servidor):
    print("Nombre:", servidor["nombre"])
    print("IP:", servidor["ip"])

diccionario = {
    "nombre": "manolo",
    "ip": "192.168.10.10"
}

muestra_servidor(diccionario)