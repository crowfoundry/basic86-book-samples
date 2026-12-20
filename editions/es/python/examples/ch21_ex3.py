def es_par(n):
    return n % 2 == 0

for n in range(1, 5):
    if es_par(n):
        print(n, "es par")
