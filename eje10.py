def is_astrong(numero):
    suma = 0
    num = ""
    numero = str(numero)
    elevado = len(numero)

    for caracter in numero:
        num= str(caracter)
        suma += int(num)**elevado

    return suma == int(numero)

print(is_astrong(153))
print(is_astrong(371))
print(is_astrong(407))
print(is_astrong(102))