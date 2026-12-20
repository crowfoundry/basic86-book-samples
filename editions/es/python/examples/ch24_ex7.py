texto = "El aula 14 abre a las 4"
vocales = 0
cifras = ""
for car in texto.lower():
    if car in "aeiou":
        vocales += 1
    elif car.isdigit():
        cifras = cifras + car
print("Vocales:", vocales, "cifras:", cifras)
print("Aula".isalpha(), "14".isdigit())
