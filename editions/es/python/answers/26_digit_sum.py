# La suma de las cifras de un número, con
# % y // en vez de texto.
def suma_digitos(n):
    total = 0
    while n > 0:
        total = total + n % 10  # última cifra
        n = n // 10             # fuera
    return total


print("1986:", suma_digitos(1986))
print("2026:", suma_digitos(2026))
print("99999:", suma_digitos(99999))
