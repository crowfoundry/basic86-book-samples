if t < 32:
    print("Coat and hat")
elif t <= 54:
    print("Coat")
else:
    print("No coat")
layers = 2 if cold else 1
while biscuits > 0:
    biscuits -= 1
for i in range(1, 11):   # 1 to 10, never 11
    if i == 7:
        continue         # skip to the next round
    if i == 9:
        break            # leave the loop
