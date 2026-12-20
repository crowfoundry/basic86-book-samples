# Die Primzahlen von 1 bis 50.
def ist_primzahl(n):
    if n < 2:
        return False  # 0 und 1 sind keine
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False  # ein Teiler passt
        d = d + 1
    return True


anzahl = 0
for n in range(1, 51):
    if ist_primzahl(n):
        print(n, end=" ")
        anzahl = anzahl + 1
print()
print(anzahl, "Primzahlen")
