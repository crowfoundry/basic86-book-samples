# RETO: El concurso de Lina
# PUNTOS: 15
# LIBRO: 23
# OBJETIVO: Hazle a Lina las cuatro cuentas de la lista, lee sus respuestas, dile
# si están bien o mal (con la respuesta correcta) y escribe la
# puntuación.
# ENTRADA:
# 7
# 10
# 4
# 12
# FIN
# ESPERADO:
# 3 + 4 = ¡Bien!
# 2 x 5 = ¡Bien!
# 10 - 7 = Mal, es 3.
# 6 + 6 = ¡Bien!
# Puntuación: 3 de 4
# FIN
# El concurso de Lina
preguntas = ["3 + 4", "2 x 5", "10 - 7", "6 + 6"]
respuestas = [7, 10, 3, 12]

puntuacion = 0
intento = int(input(preguntas[0] + " = "))
if intento == respuestas[0]:
    print("¡Bien!")
# POR HACER: haz las cuatro preguntas con un
# bucle, di qué está mal y escribe la
# puntuación.
