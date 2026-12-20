# Summan av ett tals siffror, med
# % och // i stället för text.
def siffersumma(n):
    totalt = 0
    while n > 0:
        totalt = totalt + n % 10  # sista
        n = n // 10       # ta bort den
    return totalt


print("1986:", siffersumma(1986))
print("2026:", siffersumma(2026))
print("99999:", siffersumma(99999))
