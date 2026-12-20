def est_pair(n):
    return n % 2 == 0

for n in range(1, 5):
    if est_pair(n):
        print(n, "est pair")
