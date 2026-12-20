septini = 0
for n in range(1, 101):
    if n % 7 == 0:
        septini += 1
print("Dalās ar 7:", septini)
for akmens in range(6, 0, -1):
    if akmens == 4:
        continue
    print(akmens, end=" ")
print("Mājās!")
