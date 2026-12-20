# El bosque de Edgar: una función, cinco
# árboles.
import zm801


def dibujar_arbol(x, altura):
    """Un tronco naranja con una copa verde."""
    arriba = 90 - altura  # y crece hacia abajo
    zm801.rect(x - 2, arriba, 4, altura, 6,
               fill=True)
    zm801.circle(x, arriba, 8, 2, fill=True)


zm801.screen()
dibujar_arbol(20, 20)
dibujar_arbol(50, 30)
dibujar_arbol(80, 25)
dibujar_arbol(110, 35)
dibujar_arbol(140, 15)
print("5 árboles plantados")
