def numeros_armstrong():
    numeros = []
    for i in range(1000):
        if i >9:
            num = str(i)
            elevado = len(num)
            suma = 0 
            
            for caracter in num:
                suma += int(caracter) ** elevado

            if suma == i:
                numeros.append(i) 
                
    return numeros
print(numeros_armstrong())