numero = int(input("Dime un número: "))

suma = 0

for i in range(1, numero + 1):
    suma = suma + i
    if i < numero:
        print(i, end=" + ")
    else:
        print(i, end=" = ")

print(suma)

