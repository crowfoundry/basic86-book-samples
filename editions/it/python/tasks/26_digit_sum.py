# MISSIONE: Somma delle cifre
# PUNTI: 10
# LIBRO: 21
# OBIETTIVO: Scrivi somma_cifre(n) che restituisce la somma delle cifre di n usando
# % e // (non il testo). Stampala per 1986, 2026 e 99999.
# ATTESO:
# 1986: 24
# 2026: 10
# 99999: 45
# FINE
# La somma delle cifre di un numero
def somma_cifre(n):
    totale = 0
    # TODO: somma ogni cifra, non solo l'ultima.
    totale = totale + n % 10
    return totale


print("1986:", somma_cifre(1986))
print("2026:", somma_cifre(2026))
print("99999:", somma_cifre(99999))
