if t < 0:
    print("Jacke und Mütze")
elif t <= 12:
    print("Jacke")
else:
    print("Keine Jacke")
schichten = 2 if kalt else 1
while kekse > 0:
    kekse -= 1
for i in range(1, 11):   # 1 bis 10, nie 11
    if i == 7:
        continue         # zur nächsten Runde
    if i == 9:
        break            # raus aus der Schleife
