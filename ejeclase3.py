def calcular_suma_entre_nums(cadena):
    tmp = "0"
    suma = 0
    for caracter in cadena:

        if caracter.isdigit():
            tmp+= caracter

        elif tmp != "":
            suma += int(tmp)
            tmp = ""
            
    suma+= int(tmp)

    return suma
            


print(calcular_suma_entre_nums("abc12x3y45"))