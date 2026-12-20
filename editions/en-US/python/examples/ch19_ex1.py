import zm801

zm801.screen()
for n in range(10):
    colour = 6 if n % 2 == 0 else 2
    zm801.rect(0, n * 10, 160, 10, colour,
               fill=True)
for x in range(0, 160, 20):
    zm801.line(x, 0, x, 99, 15)
