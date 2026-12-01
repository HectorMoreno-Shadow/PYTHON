numero1 = int(input("Dime el primer numero: "))
numero2 = int(input("Dime el segundo numero: "))

if numero1 > numero2:
    print(numero1, "es mayor que", numero2)
elif numero1 < numero2:
    print(numero2, "es mayor que", numero1)
else:
    print("Los dos números son iguales")