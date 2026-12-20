def aufgabe(name, arbeit):
    anzahl = 0
    while True:
        anzahl += 1
        yield f"{name} {arbeit} {anzahl}"

aufgaben = [aufgabe("Pia", "strickt Reihe"),
            aufgabe("Edgar", "malt Pixel"),
            aufgabe("Lina", "sagt nochmal")]
for runde in range(1, 3):
    print("Runde", runde)
    for aufgabe in aufgaben:
        print("  " + next(aufgabe))
