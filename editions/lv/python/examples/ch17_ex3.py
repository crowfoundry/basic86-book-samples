for rinda in range(3):
    rindina = ""
    for kolonna in range(8):
        if (rinda + kolonna) % 2 == 0:
            rindina += "#"
        else:
            rindina += "."
    print(rindina)
