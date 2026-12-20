# UPPGIFT: Sanningstabell
# POÄNG: 10
# BOK: 13
# MÅL: Skriv ut sanningstabellen för and och or för alla fyra par av True och
# False, i raka kolumner. Använd str() innan du fyller ut:
# f"{str(a):<6}", eftersom ett sanningsvärde som fylls ut direkt skrivs
# ut som 1 eller 0.
# FÖRVÄNTAT:
# a     b     and   or
# True  True  True  True
# True  False False True
# False True  False True
# False False False False
# SLUT
# Sanningstabellen för and och or
print(f"{'a':<6}{'b':<6}{'and':<6}or")
a = True
b = True
print(f"{str(a):<6}{str(b):<6}{str(a and b):<6}{a or b}")
# TODO: de tre andra paren.
