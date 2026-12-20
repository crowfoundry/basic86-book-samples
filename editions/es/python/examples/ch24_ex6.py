aviso = "club el jueves a las cuatro"
palabras = aviso.split()
print(palabras, len(palabras))
print("-".join(palabras))
print(aviso.replace("cuatro", "cinco"))
print(aviso.count("a"), aviso.find("jue"))
print(aviso.startswith("club"))
