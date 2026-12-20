griglia = [[0] * 4 for _ in range(3)]
riserva = [riga[:] for riga in griglia]
griglia[0][0] = 1
print("Griglia riga 0:", griglia[0])
print("Riserva riga 0:", riserva[0])
