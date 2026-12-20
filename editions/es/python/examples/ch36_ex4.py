def desplazar(texto, k):
    resultado = ""
    for car in texto:
        if "a" <= car <= "z":
            puesto = ord(car) - ord("a")
            puesto = (puesto + k) % 26
            car = chr(puesto + ord("a"))
        resultado += car
    return resultado

secreto = desplazar("nos vemos el jueves", 3)
print(secreto)
print(desplazar(secreto, -3))
