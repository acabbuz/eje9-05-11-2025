def ordenar_consonantes_vocales(cadena):
    
    cadena_vocales = ""
    cadena_consonantes = ""

    for caracter in cadena:
        if caracter in "bcdfghjklmnpqrstvwxyz":
            cadena_consonantes +=caracter
        elif caracter in "aeiou":
            cadena_vocales +=caracter
        
    
    return cadena_consonantes + cadena_vocales
    

print(ordenar_consonantes_vocales("curso de programacion"))