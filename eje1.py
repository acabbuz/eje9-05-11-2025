def split2(separador, cadena):
    array = []
    palabra = ""
    for caracter in cadena:
        if caracter == separador:
            array.append(palabra)
            palabra = ""
        else:
            palabra+=caracter

    array.append(palabra)

    return array
assert(split2(" ", "buenas tardes a todos")== ["buenas","tardes","a","todos"])

def acronimo(cadena):
    not_validas = ["a", "ante", "bajo", "con", "contra", "de", "desde", "en", "entre", "hacia", "hasta","para", "por", "según", "sin", "sobre","tras","durante", "mediante" , "y", "e", "ni", "o", "u", "pero", "mas", "porque","aunque", "el","la","los","las"]
    
    palabras = split2(" ", cadena)
    acro = ""

    for palabra in palabras:
        if palabra.lower() not in not_validas:
            acro += palabra[0]
    return acro

print(acronimo("Instituto Nacional De Tecnología Industrial"))
print(acronimo("Red Nacional de los Ferrocarriles Españoles"))
