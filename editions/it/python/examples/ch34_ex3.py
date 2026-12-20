def striscia(colore, righe):
    for riga in range(righe):
        yield colore

def sciarpa():
    while True:
        yield from striscia("verde", 2)
        yield from striscia("bianco", 2)

lavoro = sciarpa()
for giorno in range(1, 6):
    print("Giovedì", giorno, next(lavoro))
