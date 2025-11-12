def letra_correcta_dni(cadena):
    cadena_letras = "TRWAGMYFPDXBNJZSQVHLCKE"
    numeros = cadena[:-1]
    
    return cadena[-1] == cadena_letras[int(numeros)%23]

assert (letra_correcta_dni("48122634X")==True)
print(letra_correcta_dni("1234562Z"))
# print(letra_correcta_dni(""))