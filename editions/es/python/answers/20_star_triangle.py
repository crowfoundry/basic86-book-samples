# Un triángulo de estrellas con un bucle
# dentro de otro.
for fila in range(1, 6):
    # el bucle de dentro imprime fila estrellas
    for estrella in range(fila):
        print("*", end="")
    print()  # terminar la fila
