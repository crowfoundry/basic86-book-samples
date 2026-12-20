import zm801

zm801.screen()
for x in range(160):
    zm801.plot(x, 98 - x * x / 256, 2)
