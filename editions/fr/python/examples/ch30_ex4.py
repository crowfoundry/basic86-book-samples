def creer_compteur():
    nombre = 0
    def numero_suivant():
        nonlocal nombre
        nombre += 1
        return nombre
    return numero_suivant

maquillage = creer_compteur()
jeu = creer_compteur()
print(maquillage(), maquillage())
print(jeu(), maquillage())
