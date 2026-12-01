lectura = input("Notas separadas por el caracter ';': " )

print(lectura, type(lectura)) # es un string

notas = lectura.split(";") # es una lista

print(notas, type(notas))

suma = 0 # Almacena la suma de las notas
for x in notas:
    suma = suma + float(x)

media = suma/len(notas)

print("Suma: ", suma)

print("Media:", media)