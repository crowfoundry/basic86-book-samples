import zm801

legs_apart = ["......#.", ".....###",
              "#....###", ".#######",
              ".######.", ".######.",
              ".#....#.", "#......#"]
legs_together = legs_apart[:6] + [
    "..#..#..", "..#..#.."]

poses = [legs_apart, legs_together]
zm801.screen()
for frame in range(20):
    zm801.cls()
    pose = poses[frame % 2]
    zm801.load(pose, frame * 7, 46, 6)
    zm801.show()
