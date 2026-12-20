def nochmal():
    anzahl = 0
    while True:
        anzahl += 1
        yield f"Nochmal! ({anzahl})"

lina = nochmal()
for zug in range(3):
    print(next(lina))
