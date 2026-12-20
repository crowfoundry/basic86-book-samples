import zm801

zm801.screen()
zm801.line(0, 99, 159, 99, 15)
zm801.line(0, 0, 0, 99, 15)
for x in range(160):
    y = 98 - x * x // 256
    zm801.plot(x, y, 2)
