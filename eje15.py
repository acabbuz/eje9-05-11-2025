def vocales_diferentes(cadena):
    vocales = "aeiou"
    cadena_letras= ""
    result = 0

    for letra in cadena :
        if letra.lower() not in cadena_letras and letra in vocales:
            cadena_letras+=letra.lower()
            result+=1
    
    return result


print(vocales_diferentes("Abaco"))
print(vocales_diferentes(""))
print(vocales_diferentes("abracadabrapartadecabra"))
print(vocales_diferentes("aeiou"))