# El lector de cifras: compara cada mancha con
# las diez plantillas limpias. Gana la que
# tiene menos píxeles distintos.
import zm801

manchas = [
    ["...###..", ".##..##.", ".....##.",
     "...###..", ".....##.", ".##..##.",
     "..####..", "......#."],
    ["..#####.", ".....##.", "....##..",
     "#..##...", "..##....", "..##....",
     "..#.....", "..#....."],
    ["..####..", "###..##.", ".##..##.",
     "...###..", ".##..##.", ".##..#..",
     "..####.#", ".#......"],
]


def diferencias(a, b):
    """Cuántos píxeles de a y b difieren."""
    recuento = 0
    for y in range(8):
        for x in range(8):
            if a[y][x] != b[y][x]:
                recuento += 1
    return recuento


def dibujar(imagen, izquierda, arriba, color):
    """Dibuja una imagen, 6 píxeles por
    cuadro."""
    for y in range(8):
        for x in range(8):
            if imagen[y][x] == "#":
                zm801.rect(izquierda + x * 6,
                           arriba + y * 6,
                           6, 6, color,
                           fill=True)


estante = ""
for i, mancha in enumerate(manchas):
    mejor = 0
    # El máximo de diferencias posibles.
    menor = 64
    for cifra in range(10):
        limpia = zm801.image(f"digit{cifra}")
        d = diferencias(mancha, limpia)
        if d < menor:
            mejor = cifra
            menor = d
    print(f"La mancha {i + 1} parece",
          f"un {mejor}",
          f"({menor} píxeles distintos)")
    estante = estante + str(mejor)
print("Estante", estante)

# la última mancha junto a su mejor plantilla
zm801.screen()
dibujar(manchas[-1], 24, 26, 15)
dibujar(zm801.image(f"digit{mejor}"),
        88, 26, 2)
