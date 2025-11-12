def letrasdiferentes(cadena):
    palabra = ""

    for caracter in cadena:
        if caracter not in palabra:
            palabra+=caracter

    return len(palabra)


print(letrasdiferentes("aaaaaaaaabbbbbbbccccccc"))