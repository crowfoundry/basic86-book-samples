if t < 0:
    print("Mētelis un cepure")
elif t <= 12:
    print("Mētelis")
else:
    print("Bez mēteļa")
kartas = 2 if auksts else 1
while cepumi > 0:
    cepumi -= 1
for i in range(1, 11):   # no 1 līdz 10, nekad 11
    if i == 7:
        continue         # uz nākamo apli
    if i == 9:
        break            # iziet no cikla
