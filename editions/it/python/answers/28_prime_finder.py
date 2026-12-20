# I numeri primi da 1 a 50.
def e_primo(n):
    if n < 2:
        return False  # 0 e 1 non sono primi
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False  # c'è un divisore
        d = d + 1
    return True


numero = 0
for n in range(1, 51):
    if e_primo(n):
        print(n, end=" ")
        numero = numero + 1
print()
print(numero, "numeri primi")
