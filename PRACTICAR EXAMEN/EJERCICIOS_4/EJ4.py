ips = ["192.168.1.1", "10.0.0.1", "172.16.0.1"]

ip_usuario = input("Introduce una IP: ").strip()

if ip_usuario in ips:
    posicion = ips.index(ip_usuario)
    print(f"La IP {ip_usuario} está en la lista en la posición {posicion}.")
else:
    print(f"La IP {ip_usuario} no está en la lista.")