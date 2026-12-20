# Lo schema a rombo di Pia, 9 x 9, in cornice.
print("+" + "-" * 9 + "+")
for riga in range(9):
    testo = "|"
    for colonna in range(9):
        # passi dal quadretto centrale (4, 4)
        dist = abs(riga - 4) + abs(colonna - 4)
        if dist == 4 or dist == 0:
            testo = testo + "#"
        else:
            testo = testo + "."
    print(testo + "|")
print("+" + "-" * 9 + "+")
