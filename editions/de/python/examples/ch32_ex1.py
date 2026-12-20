import zm801

beine_auseinander = ["......#.", ".....###",
                     "#....###", ".#######",
                     ".######.", ".######.",
                     ".#....#.", "#......#"]
beine_zusammen = beine_auseinander[:6] + [
    "..#..#..", "..#..#.."]

posen = [beine_auseinander, beine_zusammen]
zm801.screen()
for bild in range(20):
    zm801.cls()
    pose = posen[bild % 2]
    zm801.load(pose, bild * 7, 46, 6)
    zm801.show()
