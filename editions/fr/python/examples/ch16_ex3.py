septs = 0
for n in range(1, 101):
    if n % 7 == 0:
        septs += 1
print("Multiples de 7 :", septs)
for pierre in range(6, 0, -1):
    if pierre == 4:
        continue
    print(pierre, end=" ")
print("À la maison !")
