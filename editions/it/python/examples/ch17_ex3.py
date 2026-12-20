for riga in range(3):
    testo = ""
    for colonna in range(8):
        if (riga + colonna) % 2 == 0:
            testo += "#"
        else:
            testo += "."
    print(testo)
