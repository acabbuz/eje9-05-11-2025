def es_dni_valido(dni):
    cadena = "TRWAGMYFPDXBNJZSQVHLCKE"
    return 8<=len(dni)<=9 and cadena[int(dni[:-1])%23] ==dni[-1]


print(es_dni_valido("48122634X"))
print(es_dni_valido("11111111H"))