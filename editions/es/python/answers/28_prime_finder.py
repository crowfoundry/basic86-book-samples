# Los números primos del 1 al 50.
def es_primo(n):
    if n < 2:
        return False  # 0 y 1 no son primos
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False  # hay un divisor
        d = d + 1
    return True


recuento = 0
for n in range(1, 51):
    if es_primo(n):
        print(n, end=" ")
        recuento = recuento + 1
print()
print(recuento, "primos")
