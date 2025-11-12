def caracteres_en_lowcase(cadena):
    cont = 0
    for letra in cadena:
        if letra.islower():
            cont+=1

    return cont


print(caracteres_en_lowcase("BUEAs tARDES A TodOS"))
