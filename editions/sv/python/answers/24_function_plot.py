# En kurva och en rak linje, och var de
# möts. Pixlar är heltal, så uträkningarna
# använder //.
import zm801

zm801.screen()
zm801.line(0, 90, 159, 90, 15)  # x-axeln
zm801.line(80, 0, 80, 99, 15)   # y-axeln

mot_x = 0
mot_y = 0
for x in range(160):
    kurva = 90 - (x - 80) ** 2 // 80
    rak = 90 - x // 2
    zm801.plot(x, kurva, 2)
    zm801.plot(x, rak, 6)
    if kurva == rak:
        mot_x = x
        mot_y = kurva
print(f"De möts vid ({mot_x}, {mot_y})")
