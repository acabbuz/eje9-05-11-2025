def introducir_cadena_a_array(cadena):
    array = []
    for i in range(0,len(cadena)):  
        
        array += cadena[i]
    return array

def leer_array(array):
    frase = ""
    for i in range(len(array)):
        frase += array[i]
    return frase

def mover_caracteres(cadena, num):

    # cadena_array = introducir_cadena_a_array(cadena)
    # longitud = len(cadena_array)
    # array = [""] * longitud

    # for i in range(longitud):
    #     indice = (i + num) % longitud

    #     array[indice] = cadena_array[i]
    
    # return leer_array(array)
    
    
    return cadena[-num:] + cadena[:-num]



print(mover_caracteres("python",2))