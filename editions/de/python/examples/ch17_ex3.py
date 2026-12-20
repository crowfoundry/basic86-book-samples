for reihe in range(3):
    zeile = ""
    for spalte in range(8):
        if (reihe + spalte) % 2 == 0:
            zeile += "#"
        else:
            zeile += "."
    print(zeile)
