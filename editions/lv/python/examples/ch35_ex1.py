def atskaitit(n):
    if n == 0:
        print("Aiziet!")
        return
    print(n, end=" ")
    atskaitit(n - 1)

atskaitit(3)
