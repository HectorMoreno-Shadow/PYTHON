def clave_valida(login, password):
    if len(password) < 10:
        return False
    if login in password:
        return False
    return True


print(clave_valida("admin", "12345"))          # False (longitud menor que 10)
print(clave_valida("admin", "admin_segura_99"))  # False (login incluido en password)
print(clave_valida("admin", "ClaveSegura_99")) # True