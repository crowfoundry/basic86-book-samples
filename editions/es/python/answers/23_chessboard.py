# Un tablero de ajedrez de 8 x 8 casillas de
# 10 píxeles.
import zm801

zm801.screen()
blancas = 0
for fila in range(8):
    for columna in range(8):
        if (fila + columna) % 2 == 0:
            x = 40 + columna * 10
            y = 10 + fila * 10
            zm801.rect(x, y, 10, 10, 15,
                       fill=True)
            blancas = blancas + 1
        # las negras ya están ahí
zm801.rect(39, 9, 82, 82, 6)  # el marco
print("Casillas blancas:", blancas)
