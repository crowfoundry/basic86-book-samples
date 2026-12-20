# Biljettmaskiner som minns sitt antal.
def skapa_maskin(bokstav):
    antal = 0

    def nasta_biljett():
        nonlocal antal  # maskinens eget
        antal += 1
        return bokstav + str(antal)

    return nasta_biljett


maskin_a = skapa_maskin("A")
maskin_b = skapa_maskin("B")
biljetter = [maskin_a(), maskin_b(),
             maskin_a(), maskin_a(),
             maskin_b()]
print(" ".join(biljetter))

tider = [("Pia", 47), ("Edgar", 44),
         ("Benny", 52), ("Lina", 41)]
# sortera efter andra delen i varje par
ordning = sorted(tider, key=lambda par: par[1])
namn, sekunder = ordning[0]
print(f"Snabbast: {namn} {sekunder} s")
namnen = ", ".join(p[0] for p in ordning)
print("Ordning:", namnen)
