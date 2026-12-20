votes = ["pommes", "bretzels", "pommes",
         "carottes", "pommes", "bretzels"]
nombre = {}
for gouter in votes:
    nombre[gouter] = nombre.get(gouter, 0) + 1
print(nombre)
