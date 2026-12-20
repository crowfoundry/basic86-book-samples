# Die Wahrheitstabelle von and und or.
# Erst str(): ein aufgefüllter bool wird als
# 1 oder 0 ausgegeben.
print(f"{'a':<6}{'b':<6}{'and':<6}or")

a = True
b = True
paar = f"{str(a):<6}{str(b):<6}"
print(paar + f"{str(a and b):<6}{a or b}")

b = False
paar = f"{str(a):<6}{str(b):<6}"
print(paar + f"{str(a and b):<6}{a or b}")

a = False
b = True
paar = f"{str(a):<6}{str(b):<6}"
print(paar + f"{str(a and b):<6}{a or b}")

b = False
paar = f"{str(a):<6}{str(b):<6}"
print(paar + f"{str(a and b):<6}{a or b}")
