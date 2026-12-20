def otra_vez():
    recuento = 0
    while True:
        recuento += 1
        yield f"¡Otra vez! ({recuento})"

lina = otra_vez()
for turno in range(3):
    print(next(lina))
