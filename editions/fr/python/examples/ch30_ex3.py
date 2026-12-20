def creer_compteur():
    nombre = 0
    def numero_suivant():
        nombre = nombre + 1
        return nombre
    return numero_suivant

machine = creer_compteur()
print(machine())
