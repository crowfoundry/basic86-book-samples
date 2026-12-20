import zm801

def dessiner_pin(x, hauteur):
    sommet = 85 - hauteur
    demi = hauteur // 3
    zm801.line(x, sommet, x - demi, 85, 2)
    zm801.line(x, sommet, x + demi, 85, 2)
    zm801.line(x - demi, 85, x + demi, 85, 2)
    zm801.rect(x - 1, 85, 3, 5, 6, fill=True)

zm801.screen()
zm801.line(0, 90, 159, 90, 2)
for i in range(5):
    dessiner_pin(16 + i * 32, 25 + i % 2 * 15)
