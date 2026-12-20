# Des distributeurs de tickets qui se
# souviennent de leur compte.
def creer_machine(lettre):
    nombre = 0

    def ticket_suivant():
        nonlocal nombre  # celui de la machine
        nombre += 1
        return lettre + str(nombre)

    return ticket_suivant


machine_a = creer_machine("A")
machine_b = creer_machine("B")
tickets = [machine_a(), machine_b(),
           machine_a(), machine_a(),
           machine_b()]
print(" ".join(tickets))

chronos = [("Pia", 47), ("Edgar", 44),
           ("Benny", 52), ("Lina", 41)]
# trier selon le temps de chaque paire
ordre = sorted(chronos, key=lambda p: p[1])
nom, secondes = ordre[0]
print(f"Le plus rapide : {nom} {secondes} s")
noms = [p[0] for p in ordre]
print("Ordre :", ", ".join(noms))
