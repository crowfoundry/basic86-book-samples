def stripe(colour, rows):
    for row in range(rows):
        yield colour

def scarf():
    while True:
        yield from stripe("green", 2)
        yield from stripe("white", 2)

knitting = scarf()
for day in range(1, 6):
    print("Thursday", day, next(knitting))
