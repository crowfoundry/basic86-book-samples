import zm801

pattes_ecartees = ["......#.", ".....###",
                   "#....###", ".#######",
                   ".######.", ".######.",
                   ".#....#.", "#......#"]
pattes_serrees = pattes_ecartees[:6] + [
    "..#..#..", "..#..#.."]

poses = [pattes_ecartees, pattes_serrees]
zm801.screen()
for tour in range(20):
    zm801.cls()
    pose = poses[tour % 2]
    zm801.load(pose, tour * 7, 46, 6)
    zm801.show()
