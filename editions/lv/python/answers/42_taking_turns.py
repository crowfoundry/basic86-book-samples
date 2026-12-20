# Trīs darbi dalās ar vienu ZM-801 pēc kārtas.
def adit(rindas):
    for rinda in range(1, rindas + 1):
        yield f"Pija ada {rinda}. rindu"


def zimet(pikseli):
    for p in range(1, pikseli + 1):
        yield f"Edgars zīmē {p}. pikseli"


def velreiz(reizes):
    for n in range(1, reizes + 1):
        yield f"Līna saka vēlreiz {n}"


gaida = [adit(3), zimet(2), velreiz(4)]
gajieni = 0
while len(gaida) > 0:
    darbs = gaida.pop(0)  # kura kārta?
    try:
        print(next(darbs))
        gajieni += 1
    except StopIteration:
        continue  # pabeigts: iziet no rindas
    gaida.append(darbs)  # uz rindas galu
print(f"Viss padarīts pēc {gajieni} gājieniem")
