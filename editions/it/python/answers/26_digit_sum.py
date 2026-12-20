# La somma delle cifre di un numero, con
# % e // invece del testo.
def somma_cifre(n):
    totale = 0
    while n > 0:
        totale = totale + n % 10  # l'ultima
        n = n // 10               # via
    return totale


print("1986:", somma_cifre(1986))
print("2026:", somma_cifre(2026))
print("99999:", somma_cifre(99999))
