import zm801

kajas_plati = ["......#.", ".....###",
               "#....###", ".#######",
               ".######.", ".######.",
               ".#....#.", "#......#"]
kajas_kopa = kajas_plati[:6] + [
    "..#..#..", "..#..#.."]

pozas = [kajas_plati, kajas_kopa]
zm801.screen()
for kadrs in range(20):
    zm801.cls()
    poza = pozas[kadrs % 2]
    zm801.load(poza, kadrs * 7, 46, 6)
    zm801.show()
