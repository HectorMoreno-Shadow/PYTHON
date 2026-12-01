try:
    numero1 = int(input("Dime un numero: "))
    numero2 = int(input("Dime otro numero: "))

    division = numero1 / numero2
    print("Resultado: ", division)

except ValueError:
    print("Debe introducir un numero entero")
except ZeroDivisionError:
    print("No se puede dividir entre cero")
    
