# MISSIONE: Il conta-macchie
# PUNTI: 20
# LIBRO: 35
# OBIETTIVO: La pagina scansionata della signora Mapelli ha delle macchie
# d'inchiostro. Conta le macchie (gruppi di # che si toccano su, giù, a
# sinistra o a destra) con un riempimento ricorsivo, e stampa quante
# sono, le loro misure dalla più grande alla più piccola, e la più
# grande.
# ATTESO:
# Macchie: 6
# Misure: 5 5 4 4 2 1
# La più grande: 5
# FINE
# Contare le macchie d'inchiostro
pagina = ["##......#...",
          "##.....###..",
          "........#...",
          "..#.........",
          ".###....##..",
          "..#.....##..",
          "............",
          "#.........##"]

griglia = [list(riga) for riga in pagina]
altezza = len(griglia)
larghezza = len(griglia[0])


def riempi(x, y):
    """Segna una macchia, ne dà la misura."""
    # TODO: 0 fuori dalla pagina o su una cella
    # diversa da "#"; altrimenti segna la cella
    # e somma i quattro vicini.
    return 1


misure = []
for y in range(altezza):
    for x in range(larghezza):
        if griglia[y][x] == "#":
            misure.append(riempi(x, y))
print("Macchie:", len(misure))
