# Die Quersumme einer Zahl, mit % und //
# statt mit Text.
def quersumme(n):
    summe = 0
    while n > 0:
        summe = summe + n % 10  # letzte Ziffer
        n = n // 10             # weg damit
    return summe


print("1986:", quersumme(1986))
print("2026:", quersumme(2026))
print("99999:", quersumme(99999))
