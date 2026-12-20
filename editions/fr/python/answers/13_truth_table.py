# La table de vérité de and et de or.
# D'abord str() : un bool complété
# s'affiche 1 ou 0.
print(f"{'a':<6}{'b':<6}{'and':<6}or")

a = True
b = True
paire = f"{str(a):<6}{str(b):<6}"
print(paire + f"{str(a and b):<6}{a or b}")

b = False
paire = f"{str(a):<6}{str(b):<6}"
print(paire + f"{str(a and b):<6}{a or b}")

a = False
b = True
paire = f"{str(a):<6}{str(b):<6}"
print(paire + f"{str(a and b):<6}{a or b}")

b = False
paire = f"{str(a):<6}{str(b):<6}"
print(paire + f"{str(a and b):<6}{a or b}")
