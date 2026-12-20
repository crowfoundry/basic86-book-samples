import zm801

isar = ["......#.", ".....###",
        "#....###", ".#######",
        ".######.", ".######.",
        ".#....#.", "#......#"]
ihop = isar[:6] + [
    "..#..#..", "..#..#.."]

stallningar = [isar, ihop]
zm801.screen()
for ruta in range(20):
    zm801.cls()
    stallning = stallningar[ruta % 2]
    zm801.load(stallning, ruta * 7, 46, 6)
    zm801.show()
