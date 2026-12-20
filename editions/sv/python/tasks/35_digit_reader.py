# UPPGIFT: Sifferläsaren
# POÄNG: 20
# BOK: 27
# MÅL: Bibliotekets skanner har tre kladdiga hyllsiffror (i startkoden som
# listor med strängar på 8 gånger 8). Jämför var och en med ZM-801:s
# rena mallar zm801.image("digit0") till "digit9": räkna pixlarna som
# skiljer sig, och mallen med minst skillnader är svaret. Skriv ut
# svaret och antalet för var och en, och sedan hyllnumret. Rita den
# sista kladden (vit) och dess bästa mall (grön) bredvid varandra, 6
# pixlar per ruta, vid (24, 26) och (88, 26).
# FÖRVÄNTAT:
# Kladd 1 liknar 3 (2 pixlar skiljer sig)
# Kladd 2 liknar 7 (4 pixlar skiljer sig)
# Kladd 3 liknar 8 (5 pixlar skiljer sig)
# Hylla 378
# SLUT
# Sifferläsaren
import zm801

flackar = [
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


def skillnader(a, b):
    """Hur många pixlar i a och b som skiljer sig."""
    # TODO: jämför bilderna pixel för pixel.
    return 0


for rad in zm801.image("digit3"):
    print(rad)
# TODO: hitta för varje kladd mallen med minst
# skillnader; skriv ut den, och sedan hyllnumret;
# rita den sista kladden och dess mall.
