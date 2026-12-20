import zm801

patas_abiertas = ["......#.", ".....###",
                  "#....###", ".#######",
                  ".######.", ".######.",
                  ".#....#.", "#......#"]
patas_juntas = patas_abiertas[:6] + [
    "..#..#..", "..#..#.."]

posturas = [patas_abiertas, patas_juntas]
zm801.screen()
for fotograma in range(20):
    zm801.cls()
    postura = posturas[fotograma % 2]
    zm801.load(postura, fotograma * 7, 46, 6)
    zm801.show()
