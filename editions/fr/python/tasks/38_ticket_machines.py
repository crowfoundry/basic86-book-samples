# DÉFI: Les distributeurs de tickets
# POINTS: 15
# LIVRE: 30
# BUT: Écris creer_machine(lettre) qui rend une fonction donnant le ticket
# suivant (A1, A2, ...) et qui se souvient de son propre compte. Sers
# deux files chacune à son tour, puis trie les temps de la course en sac
# par temps avec key=.
# ATTENDU:
# A1 B1 A2 A3 B2
# Le plus rapide : Lina 41 s
# Ordre : Lina, Edgar, Pia, Benny
# FIN
# Les distributeurs de tickets
def creer_machine(lettre):
    nombre = 0

    def ticket_suivant():
        # À FAIRE : dis à Python que nombre est le compte
        # de la machine, pas un nouveau nom.
        nombre += 1
        return lettre + str(nombre)

    return ticket_suivant


machine_a = creer_machine("A")
# À FAIRE : une machine pour B, et les tickets
# A1 B1 A2 A3 B2 sur une seule ligne.
print(machine_a())

chronos = [("Pia", 47), ("Edgar", 44),
           ("Benny", 52), ("Lina", 41)]
# À FAIRE : trie par temps, affiche le plus rapide et l'ordre.
