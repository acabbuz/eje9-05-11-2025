def palabra_escondida(cadena,palabra_escondida,reemplazo,num_reemplazos):
    cont = 0
    palabra = ""
    cadena_final = ""
    cont2= 0
    if len(palabra_escondida) > 0:

        for i in range(len(cadena)):
            
            if (cont <  len(palabra_escondida) and cadena[i] == palabra_escondida[cont]) and cont2<num_reemplazos:
                palabra+=palabra_escondida[cont]
                cont+=1

                if len(palabra) == len(palabra_escondida):
                    cadena_final+=reemplazo
                    cont2+=1
                    palabra = ""
                    cont= 0

            else :
                if cont>0:
                    cadena_final += palabra
                    palabra = ""
                    cont = 0
                cadena_final+=cadena[i]

    return cadena_final

print(palabra_escondida("lalalaalalaalaalalaalaalallalalalalalaalaalalalalalalalalalaalalaalalaalaalalaalalalalalalalalalalalalalalalalaalaalaal","la", "chupa" , 40))