# Función con dos parámetros
def imprime_linea(letra, longitud):
    print(letra*longitud)

# Invocaciones posicionales con diferentes valores
imprime_linea("*", 5)
imprime_linea("#", 6)

# Invocación con nombres, puede cambiar el orden
imprime_linea(longitud=10, letra="&")