def factorielle(n):
    if n == 1:
        return 1
    return n * factorielle(n - 1)

for n in range(3, 6):
    print(f"{n}! = {factorielle(n)}")
