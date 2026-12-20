# UPPGIFT: Biljettmaskinerna
# POÄNG: 15
# BOK: 30
# MÅL: Skriv skapa_maskin(bokstav) som returnerar en funktion som ger nästa
# kölapp (A1, A2, ...) och kommer ihåg sitt eget antal. Betjäna två köer
# turvis, och sortera sedan säckloppstiderna efter tid med key=.
# FÖRVÄNTAT:
# A1 B1 A2 A3 B2
# Snabbast: Lina 41 s
# Ordning: Lina, Edgar, Pia, Benny
# SLUT
# Biljettmaskiner
def skapa_maskin(bokstav):
    antal = 0

    def nasta_biljett():
        # TODO: säg till Python att antal är
        # maskinens eget antal, inte ett nytt namn.
        antal += 1
        return bokstav + str(antal)

    return nasta_biljett


maskin_a = skapa_maskin("A")
# TODO: en maskin för B, och kölapparna
# A1 B1 A2 A3 B2 på en rad.
print(maskin_a())

tider = [("Pia", 47), ("Edgar", 44),
         ("Benny", 52), ("Lina", 41)]
# TODO: sortera efter tid, skriv ut den snabbaste
# och ordningen.
