equipo = {
    "hostname": "server01",
    "ip": "192.168.1.10",
    "so": "Linux"
}

clave = input("Dime una clave: ")

if clave in equipo:
    print("Existe la clave")
else:
    print("No existe la clave")