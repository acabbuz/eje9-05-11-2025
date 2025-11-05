def palabra_escondida(cadena,palabra_escondida):
    cont = 0
    palabra = ""
    result = False

    if len(palabra_escondida) > 0:
        for i in range(len(cadena)):
            if cont <  len(palabra_escondida) and cadena[i] == palabra_escondida[cont]  :
                palabra+=palabra_escondida[cont]
                cont+=1

        if palabra == palabra_escondida:
            result  = True

    return result
        
    
print(palabra_escondida("supercalifragilisticoespialidoso","coes"))
print(palabra_escondida("supercalifragilisticoespialidoso","fragil"))
print(palabra_escondida("supercalifragilisticoespialidoso"," "))
