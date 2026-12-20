# El concurso de Lina: dos listas que van
# a la par, posición a posición.
preguntas = ["3 + 4", "2 x 5",
             "10 - 7", "6 + 6"]
respuestas = [7, 10, 3, 12]

puntuacion = 0
for i in range(len(preguntas)):
    intento = int(input(preguntas[i] + " = "))
    if intento == respuestas[i]:
        print("¡Bien!")
        puntuacion = puntuacion + 1
    else:
        print(f"Mal, es {respuestas[i]}.")
print(f"Puntuación: {puntuacion}",
      f"de {len(preguntas)}")
