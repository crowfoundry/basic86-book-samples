def raya(color, filas):
    for fila in range(filas):
        yield color

def bufanda():
    while True:
        yield from raya("verde", 2)
        yield from raya("blanca", 2)

labor = bufanda()
for dia in range(1, 6):
    print("Jueves", dia, next(labor))
