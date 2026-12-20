# La tavola di verità di and e or.
# Prima str(): un bool allineato dà 1 o 0.
print(f"{'a':<6}{'b':<6}{'and':<6}or")

a = True
b = True
coppia = f"{str(a):<6}{str(b):<6}"
print(coppia + f"{str(a and b):<6}{a or b}")

b = False
coppia = f"{str(a):<6}{str(b):<6}"
print(coppia + f"{str(a and b):<6}{a or b}")

a = False
b = True
coppia = f"{str(a):<6}{str(b):<6}"
print(coppia + f"{str(a and b):<6}{a or b}")

b = False
coppia = f"{str(a):<6}{str(b):<6}"
print(coppia + f"{str(a and b):<6}{a or b}")
