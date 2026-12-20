# Ciparu lasītājs: katru traipu salīdzina ar
# desmit tīrajiem paraugiem. Uzvar paraugs ar
# vismazāk atšķirīgiem pikseļiem.
import zm801

traipi = [
    ["...###..", ".##..##.", ".....##.",
     "...###..", ".....##.", ".##..##.",
     "..####..", "......#."],
    ["..#####.", ".....##.", "....##..",
     "#..##...", "..##....", "..##....",
     "..#.....", "..#....."],
    ["..####..", "###..##.", ".##..##.",
     "...###..", ".##..##.", ".##..#..",
     "..####.#", ".#......"],
]


def atskiribas(a, b):
    """Cik pikseļu atšķiras bildēs a un b."""
    skaits = 0
    for y in range(8):
        for x in range(8):
            if a[y][x] != b[y][x]:
                skaits += 1
    return skaits


def zimet(attels, kreisa, augsa, krasa):
    """Uzzīmē bildi, 6 pikseļi rūtiņai."""
    for y in range(8):
        for x in range(8):
            if attels[y][x] == "#":
                zm801.rect(kreisa + x * 6,
                           augsa + y * 6,
                           6, 6, krasa,
                           fill=True)


plaukts = ""
for i, traips in enumerate(traipi):
    labakais = 0
    # Lielākais iespējamais atšķirību skaits.
    mazakais = 64
    for cipars in range(10):
        tirs = zm801.image(f"digit{cipars}")
        d = atskiribas(traips, tirs)
        if d < mazakais:
            labakais = cipars
            mazakais = d
    print(f"{i + 1}. traips ir {labakais}",
          f"({mazakais} pikseļi atšķiras)")
    plaukts = plaukts + str(labakais)
print("Plaukts", plaukts)

# pēdējais traips blakus labākajam paraugam
zm801.screen()
zimet(traipi[-1], 24, 26, 15)
paraugs = zm801.image(f"digit{labakais}")
zimet(paraugs, 88, 26, 2)
