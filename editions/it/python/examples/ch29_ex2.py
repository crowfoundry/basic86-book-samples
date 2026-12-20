griglia = [[0] * 8 for _ in range(8)]
griglia[2][5] = 1
print(griglia[0] is griglia[7])
print([riga[5] for riga in griglia])
