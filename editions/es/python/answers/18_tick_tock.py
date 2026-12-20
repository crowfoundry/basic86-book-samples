# Tic-tac: «los dos» se comprueba primero,
# o el 15 solo diría tic.
for n in range(1, 16):
    if n % 15 == 0:
        print("tic-tac")
    elif n % 3 == 0:
        print("tic")
    elif n % 5 == 0:
        print("tac")
    else:
        print(n)
