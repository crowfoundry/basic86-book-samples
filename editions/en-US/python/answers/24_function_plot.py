# A curve and a straight line, and where
# they meet. Pixels are whole numbers,
# so the sums use //.
import zm801

zm801.screen()
zm801.line(0, 90, 159, 90, 15)  # x axis
zm801.line(80, 0, 80, 99, 15)   # y axis

meet_x = 0
meet_y = 0
for x in range(160):
    curve = 90 - (x - 80) ** 2 // 80
    straight = 90 - x // 2
    zm801.plot(x, curve, 2)
    zm801.plot(x, straight, 6)
    if curve == straight:
        meet_x = x
        meet_y = curve
print(f"They meet at ({meet_x}, {meet_y})")
