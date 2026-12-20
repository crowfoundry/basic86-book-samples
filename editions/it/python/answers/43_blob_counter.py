# Contare le macchie su una pagina scansionata.
pagina = ["##......#...",
          "##.....###..",
          "........#...",
          "..#.........",
          ".###....##..",
          "..#.....##..",
          "............",
          "#.........##"]

# il testo non si può cambiare, quindi una
# griglia di liste che riempi può segnare
griglia = [list(riga) for riga in pagina]
altezza = len(griglia)
larghezza = len(griglia[0])


def riempi(x, y):
    """Segna una macchia, ne dà la misura."""
    if not 0 <= x < larghezza:
        return 0  # fuori dalla pagina
    if not 0 <= y < altezza:
        return 0
    if griglia[y][x] != "#":
        return 0  # vuoto, o già segnato
    griglia[y][x] = "o"  # contato
    return (1 + riempi(x + 1, y)
            + riempi(x - 1, y)
            + riempi(x, y + 1)
            + riempi(x, y - 1))


misure = []
for y in range(altezza):
    for x in range(larghezza):
        if griglia[y][x] == "#":
            misure.append(riempi(x, y))

misure.sort(reverse=True)
print("Macchie:", len(misure))
print("Misure:",
      " ".join(str(m) for m in misure))
print("La più grande:", misure[0])
