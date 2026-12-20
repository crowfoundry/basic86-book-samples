# Räkna bläckplumparna på en inskannad sida.
sida = ["##......#...",
        "##.....###..",
        "........#...",
        "..#.........",
        ".###....##..",
        "..#.....##..",
        "............",
        "#.........##"]

# text kan inte ändras, så gör ett rutnät
# av listor som fyll kan märka
rutnat = [list(rad) for rad in sida]
hojd = len(rutnat)
bredd = len(rutnat[0])


def fyll(x, y):
    """Märker en plump, ger storleken."""
    if not 0 <= x < bredd:
        return 0  # utanför sidan
    if not 0 <= y < hojd:
        return 0
    if rutnat[y][x] != "#":
        return 0  # tom, eller redan märkt
    rutnat[y][x] = "o"  # räknad
    return (1 + fyll(x + 1, y) + fyll(x - 1, y)
            + fyll(x, y + 1) + fyll(x, y - 1))


storlekar = []
for y in range(hojd):
    for x in range(bredd):
        if rutnat[y][x] == "#":
            storlekar.append(fyll(x, y))

storlekar.sort(reverse=True)
print("Plumpar:", len(storlekar))
print("Storlekar:",
      " ".join(str(s) for s in storlekar))
print("Störst:", storlekar[0])
