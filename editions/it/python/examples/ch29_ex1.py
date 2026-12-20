griglia = [[0] * 8] * 8
griglia[2][5] = 1
for riga in griglia:
    print("".join(str(p) for p in riga))
