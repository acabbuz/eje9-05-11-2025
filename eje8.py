def pasar_minus_quitar_espacios(cadena):
    cadena_buena = ""
    for letra in cadena:
        if letra != " ":
            cadena_buena+=letra.lower()
    return cadena_buena

def dar_vuelta(cadena):
    cadena_formateda = ""
    for letra in cadena:
            cadena_formateda=letra+ cadena_formateda

    return cadena_formateda

def palindroma(cadena):
    return pasar_minus_quitar_espacios(cadena) == pasar_minus_quitar_espacios(dar_vuelta(cadena))

print(palindroma("reconocer"))
print(palindroma("Se verlas Al reves"))
print(palindroma("Se es o no Se es"))