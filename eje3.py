def sumar_numeros_entre_letras(cadena):
    suma = 0
    num = ""
    longitud = len(cadena)
    for i in range(longitud):
        if cadena[i].isdigit():
            num +=  cadena[i]
        elif num != "":
            suma+=int(num)
            num = ""
    
    suma+=int(num)

    return suma

print(sumar_numeros_entre_letras("acb12x3y45"))
print(sumar_numeros_entre_letras("1cb14x6y20"))
#print(sumar_numeros_entre_letras(""))