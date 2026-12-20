# UPPGIFT: Fläckräknaren
# POÄNG: 20
# BOK: 35
# MÅL: Fru Nyckelbys inskannade sida har bläckplumpar. Räkna plumparna
# (grupper av # som rör varandra uppåt, nedåt, åt vänster eller åt
# höger) med en rekursiv fyllning, och skriv ut hur många, deras
# storlekar från störst till minst, och den största.
# FÖRVÄNTAT:
# Plumpar: 6
# Storlekar: 5 5 4 4 2 1
# Störst: 5
# SLUT
# Räkna bläckplumparna
sida = ["##......#...",
        "##.....###..",
        "........#...",
        "..#.........",
        ".###....##..",
        "..#.....##..",
        "............",
        "#.........##"]

rutnat = [list(rad) for rad in sida]
hojd = len(rutnat)
bredd = len(rutnat[0])


def fyll(x, y):
    """Märker en hel plump, returnerar dess storlek."""
    # TODO: 0 utanför sidan eller om rutan inte är "#"
    # (tom eller redan märkt). Annars märk rutan
    # och lägg till de fyra grannarna.
    return 1


storlekar = []
for y in range(hojd):
    for x in range(bredd):
        if rutnat[y][x] == "#":
            storlekar.append(fyll(x, y))
print("Plumpar:", len(storlekar))
