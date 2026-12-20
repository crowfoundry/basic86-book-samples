# En stjärntriangel med en loop i en loop.
for rad in range(1, 6):
    # den inre loopen skriver ut rad stjärnor
    for stjarna in range(rad):
        print("*", end="")
    print()  # avsluta raden
