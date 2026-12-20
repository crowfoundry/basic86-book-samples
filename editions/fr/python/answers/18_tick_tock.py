# Tic-tac : « les deux » doit être vérifié en
# premier, sinon 15 dirait seulement tic.
for n in range(1, 16):
    if n % 15 == 0:
        print("tic-tac")
    elif n % 3 == 0:
        print("tic")
    elif n % 5 == 0:
        print("tac")
    else:
        print(n)
