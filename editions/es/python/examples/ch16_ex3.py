sietes = 0
for n in range(1, 101):
    if n % 7 == 0:
        sietes += 1
print("Múltiplos de 7:", sietes)
for piedra in range(6, 0, -1):
    if piedra == 4:
        continue
    print(piedra, end=" ")
print("¡A casa!")
