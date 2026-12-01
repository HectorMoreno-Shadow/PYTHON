def muestra_servidor(servidor):
    estado = "Up" if servidor["activo"] else "Down"
    print("Nombre:", servidor["nombre"])
    print("IP:", servidor["ip"])
    print("Estado:", estado)


equipo = {
    "nombre": "srv-web-01",
    "ip": "192.168.1.10",
    "activo": True
}

muestra_servidor(equipo)