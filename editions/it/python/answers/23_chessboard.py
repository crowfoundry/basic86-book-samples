# Scacchiera 8 x 8, quadretti da 10 pixel.
import zm801

zm801.screen()
bianchi = 0
for riga in range(8):
    for colonna in range(8):
        if (riga + colonna) % 2 == 0:
            x = 40 + colonna * 10
            y = 10 + riga * 10
            zm801.rect(x, y, 10, 10, 15,
                       fill=True)
            bianchi = bianchi + 1
        # i quadretti neri ci sono già
zm801.rect(39, 9, 82, 82, 6)  # la cornice
print("Quadretti bianchi:", bianchi)
