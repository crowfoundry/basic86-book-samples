siebener = 0
for n in range(1, 101):
    if n % 7 == 0:
        siebener += 1
print("Vielfache von 7:", siebener)
for stein in range(6, 0, -1):
    if stein == 4:
        continue
    print(stein, end=" ")
print("Zuhause!")
