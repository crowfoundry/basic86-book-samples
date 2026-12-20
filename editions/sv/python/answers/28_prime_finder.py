# Primtalen från 1 till 50.
def ar_primtal(n):
    if n < 2:
        return False  # 0 och 1 är inte primtal
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False  # en delare passar
        d = d + 1
    return True


antal = 0
for n in range(1, 51):
    if ar_primtal(n):
        print(n, end=" ")
        antal = antal + 1
print()
print(antal, "primtal")
