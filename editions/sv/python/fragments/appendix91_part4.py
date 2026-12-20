if t < 0:
    print("Jacka och mössa")
elif t <= 12:
    print("Jacka")
else:
    print("Ingen jacka")
lager = 2 if kallt else 1
while kex > 0:
    kex -= 1
for i in range(1, 11):   # 1 till 10, aldrig 11
    if i == 7:
        continue         # hoppa till nästa varv
    if i == 9:
        break            # lämna loopen
