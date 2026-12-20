def e_pari(n):
    return n % 2 == 0

for n in range(1, 5):
    if e_pari(n):
        print(n, "è pari")
