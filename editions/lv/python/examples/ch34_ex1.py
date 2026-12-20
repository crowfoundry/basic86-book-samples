def velreiz():
    skaits = 0
    while True:
        skaits += 1
        yield f"Vēlreiz! ({skaits})"

lina = velreiz()
for gajiens in range(3):
    print(next(lina))
