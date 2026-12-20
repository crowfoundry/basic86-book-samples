# UZDEVUMS: Traipu skaitītājs
# PUNKTI: 20
# GRĀMATA: 35
# MĒRĶIS: Atslēdziņas kundzes ieskenētajā lapā ir tintes traipi. Ar rekursīvu
# aizpildīšanu saskaiti traipus (`#` grupas, kas saskaras uz augšu, uz
# leju, pa kreisi vai pa labi) un izvadi, cik to ir, to izmērus no
# lielākā līdz mazākajam un lielāko.
# SAGAIDĀMS:
# Traipi: 6
# Izmēri: 5 5 4 4 2 1
# Lielākais: 5
# BEIGAS
# Skaitām tintes traipus
lapa = ["##......#...",
        "##.....###..",
        "........#...",
        "..#.........",
        ".###....##..",
        "..#.....##..",
        "............",
        "#.........##"]

rezgis = [list(rinda) for rinda in lapa]
augstums = len(rezgis)
platums = len(rezgis[0])


def aizpildit(x, y):
    """Atzīmē visu traipu, atdod tā izmēru."""
    # TODO: 0 ārpus lapas vai uz rūtiņas, kas nav "#";
    # citādi atzīmē rūtiņu un pieskaiti četrus kaimiņus.
    return 1


izmeri = []
for y in range(augstums):
    for x in range(platums):
        if rezgis[y][x] == "#":
            izmeri.append(aizpildit(x, y))
print("Traipi:", len(izmeri))
