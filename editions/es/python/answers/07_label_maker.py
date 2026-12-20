# La etiqueta de Option: cada valor y su tipo.
nombre = "Option"
edad = 4
peso = 7.5
buen_perro = True

print("Nombre:", nombre,
      "(" + type(nombre).__name__ + ")")
print("Edad:", edad,
      "(" + type(edad).__name__ + ")")
print("Peso:", peso,
      "(" + type(peso).__name__ + ")")
print("Buen perro:", buen_perro,
      "(" + type(buen_perro).__name__ + ")")

# escrito como texto: primero, a número
texto_edad = "4"
print("Edad el año que viene:",
      int(texto_edad) + 1)
