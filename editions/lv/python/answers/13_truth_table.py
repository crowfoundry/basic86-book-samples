# and un or patiesuma tabula. str() pārvērš
# bool vārdā, citādi papildināts tas izvadītos
# kā 1 vai 0.
print(f"{'a':<6}{'b':<6}{'and':<6}or")

a = True
b = True
paris = f"{str(a):<6}{str(b):<6}"
print(paris + f"{str(a and b):<6}{a or b}")

b = False
paris = f"{str(a):<6}{str(b):<6}"
print(paris + f"{str(a and b):<6}{a or b}")

a = False
b = True
paris = f"{str(a):<6}{str(b):<6}"
print(paris + f"{str(a and b):<6}{a or b}")

b = False
paris = f"{str(a):<6}{str(b):<6}"
print(paris + f"{str(a and b):<6}{a or b}")
