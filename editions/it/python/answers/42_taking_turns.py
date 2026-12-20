# Tre lavori si dividono uno ZM-801, a turno.
def lavora(ferri):
    for ferro in range(1, ferri + 1):
        yield f"Pia lavora il ferro {ferro}"


def disegna(pixel):
    for p in range(1, pixel + 1):
        yield f"Edgar disegna il pixel {p}"


def ancora(volte):
    for n in range(1, volte + 1):
        yield f"Lina dice ancora {n}"


coda = [lavora(3), disegna(2), ancora(4)]
turni = 0
while len(coda) > 0:
    lavoro = coda.pop(0)  # a chi tocca?
    try:
        print(next(lavoro))
        turni += 1
    except StopIteration:
        continue  # finito: esce dalla coda
    coda.append(lavoro)  # in fondo alla coda
print(f"Tutto fatto dopo {turni} turni")
