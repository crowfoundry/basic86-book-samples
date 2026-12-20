def encore():
    nombre = 0
    while True:
        nombre += 1
        yield f"Encore ! ({nombre})"

lina = encore()
for tour in range(3):
    print(next(lina))
