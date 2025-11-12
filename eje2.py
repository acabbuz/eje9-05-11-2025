def split_modificado(cadena):
    array = []
    palabra = ""
    for caracter in cadena:
        if caracter == " ":
            array.append(palabra)
            palabra = ""
        else:
            palabra+=caracter

    array.append(palabra)

    return array

assert(split_modificado("buenas tardes a todos") == ["buenas","tardes","a","todos"])

def a_camelcase(frase):
    array = split_modificado(frase)
    cadena = ""

    for palabra in array:
        cadena += palabra[0].upper() + palabra[1:]
        
    return cadena



print(a_camelcase("hola mundo cluel"))