if t < 0:
    print("Cappotto e berretto")
elif t <= 12:
    print("Cappotto")
else:
    print("Niente cappotto")
strati = 2 if freddo else 1
while biscotti > 0:
    biscotti -= 1
for i in range(1, 11):   # da 1 a 10, mai 11
    if i == 7:
        continue         # salta al giro dopo
    if i == 9:
        break            # esci dal ciclo
