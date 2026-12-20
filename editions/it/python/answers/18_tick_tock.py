# Tic-tac: «tutti e due» va controllato per
# primo, se no il 15 direbbe solo tic.
for n in range(1, 16):
    if n % 15 == 0:
        print("tic-tac")
    elif n % 3 == 0:
        print("tic")
    elif n % 5 == 0:
        print("tac")
    else:
        print(n)
