# RETO: El tablero de ajedrez
# PUNTOS: 10
# LIBRO: 19
# OBJETIVO: Dibuja un tablero de ajedrez de 8 por 8 con casillas de 10 píxeles,
# empezando en (40, 10): blanca donde (fila + columna) % 2 == 0 y negra
# en las demás, con un marco naranja alrededor. Imprime cuántas casillas
# blancas has dibujado.
# ESPERADO:
# Casillas blancas: 32
# FIN
# Un tablero de ajedrez
import zm801

zm801.screen()
blancas = 0
for fila in range(8):
    # POR HACER: un bucle para las columnas, y
    # una casilla blanca donde
    # (fila + columna) % 2 == 0.
    zm801.rect(40, 10 + fila * 10, 10, 10, 15,
               fill=True)
zm801.rect(39, 9, 82, 82, 6)
print("Casillas blancas:", blancas)
