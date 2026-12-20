def compte_a_rebours(n):
    if n == 0:
        print("Partez !")
        return
    print(n, end=" ")
    compte_a_rebours(n - 1)

compte_a_rebours(3)
