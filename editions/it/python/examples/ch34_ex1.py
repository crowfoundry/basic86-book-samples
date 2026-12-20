def ancora():
    numero = 0
    while True:
        numero += 1
        yield f"Ancora! ({numero})"

lina = ancora()
for turno in range(3):
    print(next(lina))
