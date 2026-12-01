def puerto_valido(puerto):
    return 1 <= puerto <= 65535

print(puerto_valido(80))     # True
print(puerto_valido(0))      # False
print(puerto_valido(70000))  # False