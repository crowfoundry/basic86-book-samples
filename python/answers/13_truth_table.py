# The truth table of and and or.
# str() first: a padded bool prints as 1 or 0.
print(f"{'a':<6}{'b':<6}{'and':<6}or")

a = True
b = True
pair = f"{str(a):<6}{str(b):<6}"
print(pair + f"{str(a and b):<6}{a or b}")

b = False
pair = f"{str(a):<6}{str(b):<6}"
print(pair + f"{str(a and b):<6}{a or b}")

a = False
b = True
pair = f"{str(a):<6}{str(b):<6}"
print(pair + f"{str(a and b):<6}{a or b}")

b = False
pair = f"{str(a):<6}{str(b):<6}"
print(pair + f"{str(a and b):<6}{a or b}")
