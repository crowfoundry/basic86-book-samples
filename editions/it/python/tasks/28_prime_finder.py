# MISSIONE: Trova i numeri primi
# PUNTI: 15
# LIBRO: 21
# OBIETTIVO: Scrivi e_primo(n) che prova i divisori da 2 finché d * d <= n, e
# stampa i numeri primi da 1 a 50 su una riga, poi quanti sono.
# ATTESO:
# 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47
# 15 numeri primi
# FINE
# I numeri primi da 1 a 50
def e_primo(n):
    # TODO: prova i divisori da 2 finché d * d <= n.
    return n % 2 == 1


numero = 0
for n in range(1, 51):
    if e_primo(n):
        print(n, end=" ")
        numero = numero + 1
print()
print(numero, "numeri primi")
