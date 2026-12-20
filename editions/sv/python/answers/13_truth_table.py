# Sanningstabellen för and och or.
# str() först: ett utfyllt sanningsvärde
# skrivs ut som 1 eller 0.
print(f"{'a':<6}{'b':<6}{'and':<6}or")

a = True
b = True
par = f"{str(a):<6}{str(b):<6}"
print(par + f"{str(a and b):<6}{a or b}")

b = False
par = f"{str(a):<6}{str(b):<6}"
print(par + f"{str(a and b):<6}{a or b}")

a = False
b = True
par = f"{str(a):<6}{str(b):<6}"
print(par + f"{str(a and b):<6}{a or b}")

b = False
par = f"{str(a):<6}{str(b):<6}"
print(par + f"{str(a and b):<6}{a or b}")
