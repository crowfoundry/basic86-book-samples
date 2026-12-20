# RETO: La etiquetadora
# PUNTOS: 10
# LIBRO: 8
# OBJETIVO: Haz la etiqueta de Option: cada valor con el nombre de su tipo.
# Después convierte la edad, escrita como texto, en un número y súmale
# uno.
# ESPERADO:
# Nombre: Option (str)
# Edad: 4 (int)
# Peso: 7.5 (float)
# Buen perro: True (bool)
# Edad el año que viene: 5
# FIN
# La etiqueta de Option
nombre = "Option"
edad = 4
peso = 7.5
buen_perro = True

print("Nombre:", nombre,
      "(" + type(nombre).__name__ + ")")
# POR HACER: lo mismo para edad, peso y
# buen_perro.

texto_edad = "4"
# POR HACER: esta línea se para con un
# TypeError. Arréglala.
print("Edad el año que viene:", texto_edad + 1)
