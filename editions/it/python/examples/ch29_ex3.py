griglia = [[0] * 4 for _ in range(3)]
riserva = griglia.copy()
griglia[0][0] = 1
print("Riserva riga 0:", riserva[0])
print(riserva is griglia,
      riserva[0] is griglia[0])
