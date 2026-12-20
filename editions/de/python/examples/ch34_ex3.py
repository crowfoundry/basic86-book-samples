def streifen(farbe, reihen):
    for reihe in range(reihen):
        yield farbe

def schal():
    while True:
        yield from streifen("grün", 2)
        yield from streifen("weiß", 2)

stricken = schal()
for tag in range(1, 6):
    print("Donnerstag", tag, next(stricken))
