import zm801

zampe_aperte = ["......#.", ".....###",
                "#....###", ".#######",
                ".######.", ".######.",
                ".#....#.", "#......#"]
zampe_unite = zampe_aperte[:6] + [
    "..#..#..", "..#..#.."]

pose = [zampe_aperte, zampe_unite]
zm801.screen()
for fotogramma in range(20):
    zm801.cls()
    posa = pose[fotogramma % 2]
    zm801.load(posa, fotogramma * 7, 46, 6)
    zm801.show()
