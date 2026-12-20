import zm801

def rita_tall(x, hojd):
    topp = 85 - hojd
    halva = hojd // 3
    zm801.line(x, topp, x - halva, 85, 2)
    zm801.line(x, topp, x + halva, 85, 2)
    zm801.line(x - halva, 85, x + halva, 85, 2)
    zm801.rect(x - 1, 85, 3, 5, 6, fill=True)

zm801.screen()
zm801.line(0, 90, 159, 90, 2)
for i in range(5):
    rita_tall(16 + i * 32, 25 + i % 2 * 15)
