bloqueados = ["10.10.10.100", "192.168.1.200", "8,8,8,8"]

ip = input("Dime una ip: ")

if ip in bloqueados:
    print("La ip no está en la lista")
else:
    print("La ip si está en la lista")