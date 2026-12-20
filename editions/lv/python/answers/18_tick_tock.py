# Tik-tak: „abus” jāpārbauda pirmos,
# citādi 15 teiktu tikai tik.
for n in range(1, 16):
    if n % 15 == 0:
        print("tik-tak")
    elif n % 3 == 0:
        print("tik")
    elif n % 5 == 0:
        print("tak")
    else:
        print(n)
