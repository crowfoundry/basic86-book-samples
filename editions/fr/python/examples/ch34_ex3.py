def rayure(couleur, rangs):
    for rang in range(rangs):
        yield couleur

def echarpe():
    while True:
        yield from rayure("vert", 2)
        yield from rayure("blanc", 2)

tricot = echarpe()
for jour in range(1, 6):
    print("Jeudi", jour, next(tricot))
