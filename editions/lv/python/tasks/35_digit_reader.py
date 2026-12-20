# UZDEVUMS: Ciparu lasītājs
# PUNKTI: 20
# GRĀMATA: 27
# MĒRĶIS: Bibliotēkas skenerim ir trīs nosmērēti plauktu cipari (sākuma failā kā
# 8 reiz 8 tekstu saraksti). Salīdzini katru ar ZM-801 tīrajiem
# paraugiem no `zm801.image("digit0")` līdz `"digit9"`: saskaiti, cik
# pikseļu atšķiras, un paraugs ar vismazāk atšķirībām ir atbilde. Katram
# izvadi atbildi un skaitu, tad plaukta numuru. Pēdējo traipu (baltu) un
# tā labāko paraugu (zaļu) uzzīmē blakus, 6 pikseļi katrai rūtiņai, pie
# (24, 26) un (88, 26).
# SAGAIDĀMS:
# 1. traips ir 3 (2 pikseļi atšķiras)
# 2. traips ir 7 (4 pikseļi atšķiras)
# 3. traips ir 8 (5 pikseļi atšķiras)
# Plaukts 378
# BEIGAS
# Ciparu lasītājs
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
    # TODO: salīdzini bildes pikseli pa pikselim.
    return 0


for rinda in zm801.image("digit3"):
    print(rinda)
# TODO: katram traipam atrodi paraugu ar vismazāk
# atšķirībām; izvadi to, tad plaukta numuru;
# uzzīmē pēdējo traipu un tā paraugu.
