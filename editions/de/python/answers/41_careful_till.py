# Die vorsichtige Kasse: Falsche Zeilen werden
# gemeldet, gute Preise zusammengezählt.
preise = []
for zahl in range(1, 7):
    zeile = input()
    try:
        preis = int(zeile)
        if preis < 0:
            raise ValueError(
                "ein Preis ist nie negativ")
    except ValueError as e:
        print(f"Zeile {zahl}: {repr(zeile)}",
              f"ist kein Preis ({e})")
    else:
        preise.append(preis)

print(f"{len(preise)} Preise,",
      f"Summe {sum(preise)} c")
print(f"Am teuersten: {max(preise)} c")
