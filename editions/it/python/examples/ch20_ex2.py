import zm801

def disegna_pino(x, altezza):
    cima = 85 - altezza
    meta = altezza // 3
    zm801.line(x, cima, x - meta, 85, 2)
    zm801.line(x, cima, x + meta, 85, 2)
    zm801.line(x - meta, 85, x + meta, 85, 2)
    zm801.rect(x - 1, 85, 3, 5, 6, fill=True)

zm801.screen()
zm801.line(0, 90, 159, 90, 2)
for i in range(5):
    disegna_pino(16 + i * 32, 25 + i % 2 * 15)
