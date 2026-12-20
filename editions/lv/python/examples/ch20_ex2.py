import zm801

def zimet_priedi(x, augstums):
    virsotne = 85 - augstums
    puse = augstums // 3
    zm801.line(x, virsotne, x - puse, 85, 2)
    zm801.line(x, virsotne, x + puse, 85, 2)
    zm801.line(x - puse, 85, x + puse, 85, 2)
    zm801.rect(x - 1, 85, 3, 5, 6, fill=True)

zm801.screen()
zm801.line(0, 90, 159, 90, 2)
for i in range(5):
    zimet_priedi(16 + i * 32, 25 + i % 2 * 15)
