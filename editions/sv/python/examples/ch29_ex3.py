rutnat = [[0] * 4 for _ in range(3)]
reserv = rutnat.copy()
rutnat[0][0] = 1
print("Reservens rad 0:", reserv[0])
print(reserv is rutnat, reserv[0] is rutnat[0])
