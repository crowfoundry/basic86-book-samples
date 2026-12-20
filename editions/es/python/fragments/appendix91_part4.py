if t < 0:
    print("Abrigo y gorro")
elif t <= 12:
    print("Abrigo")
else:
    print("Sin abrigo")
capas = 2 if frio else 1
while galletas > 0:
    galletas -= 1
for i in range(1, 11):   # del 1 al 10, nunca 11
    if i == 7:
        continue         # a la vuelta siguiente
    if i == 9:
        break            # sal del bucle
