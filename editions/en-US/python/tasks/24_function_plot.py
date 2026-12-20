# TASK: Plotting a curve
# POINTS: 15
# BOOK: 19
# GOAL: Draw white axes along y = 90 and x = 80, then the curve y = 90 - (x -
# 80) ** 2 // 80 in green and the line y = 90 - x // 2 in orange, one
# pixel per x. Print where they meet on the screen.
# EXPECT:
# They meet at (40, 70)
# END
# A curve and a straight line
import zm801

zm801.screen()
zm801.line(0, 90, 159, 90, 15)
zm801.line(80, 0, 80, 99, 15)
for x in range(160):
    curve = 90 - (x - 80) ** 2 // 80
    zm801.plot(x, curve, 2)
    # TODO: the straight line in orange, and
    # remember where the two meet.
print("They meet at (?, ?)")
