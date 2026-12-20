# Tick-tock: "both" must be checked first,
# or 15 would only say tick.
for n in range(1, 16):
    if n % 15 == 0:
        print("tick-tock")
    elif n % 3 == 0:
        print("tick")
    elif n % 5 == 0:
        print("tock")
    else:
        print(n)
