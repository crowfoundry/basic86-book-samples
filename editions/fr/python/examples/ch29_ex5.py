def peindre(grille, x, y):
    grille[y][x] = 1

toile = [[0] * 3 for _ in range(2)]
peindre(toile, 1, 0)
print(toile)
chronos = [41, 38, 45]
print(sorted(chronos), chronos)
print(chronos.sort())
print(chronos)
