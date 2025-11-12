def contar_palabras(cadena):
    tmp = ""
    final = []

    for caracter in cadena:

        if caracter != " ":
            tmp += caracter
    
        elif caracter == " ":

            if tmp!="":
                final.append(tmp)
                tmp = ""
                
    if tmp != "":
        final.append(tmp)
    
    return len(final) 


print(contar_palabras("he estudiado mucho            "))
print(contar_palabras("No te lo crees ni tu"))