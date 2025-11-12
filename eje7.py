def numeros_en_cadena(cadena):
    cont = 0
    for caracter in cadena:
        if caracter.isdigit():
            cont+=1

    return cont

print(numeros_en_cadena("12asd254"))