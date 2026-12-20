rutnat = [[0] * 8 for _ in range(8)]
rutnat[2][5] = 1
print(rutnat[0] is rutnat[7])
print([rad[5] for rad in rutnat])
