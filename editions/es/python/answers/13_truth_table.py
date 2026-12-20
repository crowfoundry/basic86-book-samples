# La tabla de verdad de and y or.
# Primero str(): un bool con relleno sale
# como 1 o 0.
print(f"{'a':<6}{'b':<6}{'and':<6}or")

a = True
b = True
pareja = f"{str(a):<6}{str(b):<6}"
print(pareja + f"{str(a and b):<6}{a or b}")

b = False
pareja = f"{str(a):<6}{str(b):<6}"
print(pareja + f"{str(a and b):<6}{a or b}")

a = False
b = True
pareja = f"{str(a):<6}{str(b):<6}"
print(pareja + f"{str(a and b):<6}{a or b}")

b = False
pareja = f"{str(a):<6}{str(b):<6}"
print(pareja + f"{str(a and b):<6}{a or b}")
