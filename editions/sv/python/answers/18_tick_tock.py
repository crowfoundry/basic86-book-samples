# Tick-tack: ”båda” måste kontrolleras först,
# annars skulle 15 bara säga tick.
for n in range(1, 16):
    if n % 15 == 0:
        print("tick-tack")
    elif n % 3 == 0:
        print("tick")
    elif n % 5 == 0:
        print("tack")
    else:
        print(n)
