# RETO: Años de perro
# PUNTOS: 10
# LIBRO: 12
# OBJETIVO: Pregunta el nombre y la edad de un perro. En este ejercicio, cada año
# del calendario equivale a siete años de perro. Muestra el resultado
# para este año y para el siguiente. La prueba proporciona sus propias
# respuestas, así que respeta el texto de las preguntas.
# ENTRADA:
# Option
# 4
# FIN
# ESPERADO:
# ¿Nombre del perro? ¿Edad? Option tiene 4 años de persona y 28 años de perro.
# El año que viene: 35
# FIN
# Años de perro
nombre = input("¿Nombre del perro? ")
edad = input("¿Edad? ")
# POR HACER: ¿por qué 4 por 7 no da 28 aquí?
# Arréglalo y luego imprime también la edad
# de perro del año que viene.
print(nombre, "tiene", edad, "años de persona",
      "y", edad * 7, "años de perro.")
