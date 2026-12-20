# Pirmskaitļi no 1 līdz 50.
def ir_pirmskaitlis(n):
    if n < 2:
        return False  # 0 un 1 nav pirmskaitļi
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False  # dalītājs der
        d = d + 1
    return True


skaits = 0
for n in range(1, 51):
    if ir_pirmskaitlis(n):
        print(n, end=" ")
        skaits = skaits + 1
print()
print(skaits, "pirmskaitļi")
