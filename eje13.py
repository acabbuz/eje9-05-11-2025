def palabra_escondida(cadena,palabra_escondida,reemplazo):
    cont = 0
    palabra = ""
    cadena_final = ""
    
    if len(palabra_escondida) > 0:
        for i in range(len(cadena)):
            if cont <  len(palabra_escondida) and cadena[i] == palabra_escondida[cont]  :
                palabra+=palabra_escondida[cont]
                cont+=1

                if len(palabra) == len(palabra_escondida):
                    cadena_final+=reemplazo

            else :
                palabra = ""
                cadena_final+=cadena[i]

        
    return cadena_final

print(palabra_escondida("supercalifragilisticoespialidoso","super","lento"))
print(palabra_escondida("supercalifragilisticoespialidoso","fragil", "fuerte"))
print(palabra_escondida("supercalifragilisticoespialidoso"," ", "hola"))