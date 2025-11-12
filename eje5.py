def frecuencia_caracter_en_cadena(cadena,caracter):
    cont = 0
    for letra in cadena:
        if letra == caracter:
            cont+=1
    return cont


print(frecuencia_caracter_en_cadena("buenas tardes a todos","t"))