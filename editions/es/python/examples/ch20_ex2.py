import zm801

def dibujar_pino(x, altura):
    arriba = 85 - altura
    mitad = altura // 3
    zm801.line(x, arriba, x - mitad, 85, 2)
    zm801.line(x, arriba, x + mitad, 85, 2)
    zm801.line(x - mitad, 85, x + mitad, 85, 2)
    zm801.rect(x - 1, 85, 3, 5, 6, fill=True)

zm801.screen()
zm801.line(0, 90, 159, 90, 2)
for i in range(5):
    dibujar_pino(16 + i * 32, 25 + i % 2 * 15)
