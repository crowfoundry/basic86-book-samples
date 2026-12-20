# El detective de palabras: cuántas hay, la
# más larga, las que se leen igual al revés
# y las vocales.
frase = ("Pía vio un oso en el radar y "
         + "Option supo reconocer su ojo")
palabras = frase.split()
print("Palabras:", len(palabras))

mas_larga = ""
for palabra in palabras:
    if len(palabra) > len(mas_larga):
        mas_larga = palabra
print("La más larga:", mas_larga)

iguales = []
for palabra in palabras:
    # [::-1] lee la palabra al revés
    if (len(palabra) > 1
            and palabra == palabra[::-1]):
        iguales.append(palabra)
print("Iguales al revés:", " ".join(iguales))

vocales = 0
for car in frase.lower():
    if car in "aeiouáéíóúü":
        vocales = vocales + 1
print("Vocales:", vocales)
