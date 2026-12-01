ips = ["192.168.1.1", "10.0.0.1", "172.16.0.1"]

ip_usuario = (input("Dime una ip: "))

if ip_usuario in ips:
    print("Está en la lista")
    print(ips)
else:
    print("No está en la lista")
    print(ips)
