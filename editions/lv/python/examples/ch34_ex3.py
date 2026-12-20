def svitra(krasa, rindas):
    for rinda in range(rindas):
        yield krasa

def salle():
    while True:
        yield from svitra("zaļa", 2)
        yield from svitra("balta", 2)

adisana = salle()
for diena in range(1, 6):
    print("Ceturtdiena", diena, next(adisana))
