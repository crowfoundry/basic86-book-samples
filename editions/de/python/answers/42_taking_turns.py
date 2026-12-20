# Drei Aufgaben teilen sich einen ZM-801
# und wechseln sich ab.
def stricken(reihen):
    for reihe in range(1, reihen + 1):
        yield f"Pia strickt Reihe {reihe}"


def zeichnen(pixel):
    for p in range(1, pixel + 1):
        yield f"Edgar malt Pixel {p}"


def nochmal(mal):
    for n in range(1, mal + 1):
        yield f"Lina sagt nochmal {n}"


warteschlange = [stricken(3), zeichnen(2),
                 nochmal(4)]
zuege = 0
while len(warteschlange) > 0:
    # wer ist dran?
    aufgabe = warteschlange.pop(0)
    try:
        print(next(aufgabe))
        zuege += 1
    except StopIteration:
        continue  # fertig: sie geht
    warteschlange.append(aufgabe)  # hinten an
print(f"Alles fertig nach {zuege} Zügen")
