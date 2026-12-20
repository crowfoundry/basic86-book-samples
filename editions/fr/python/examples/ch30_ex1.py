def crier(texte):
    return texte.upper() + " !"

dire = crier
print(dire("au suivant"))
for travail in [crier, len]:
    print(travail("Salle 14"))
