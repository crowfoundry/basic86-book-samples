# Años de perro: input siempre da texto, así
# que la edad pasa a número con int().
nombre = input("¿Nombre del perro? ")
edad = int(input("¿Edad? "))

print(nombre, "tiene", edad, "años de persona",
      "y", edad * 7, "años de perro.")
print("El año que viene:", (edad + 1) * 7)
