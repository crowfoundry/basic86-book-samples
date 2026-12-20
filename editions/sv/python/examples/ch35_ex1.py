def nedrakning(n):
    if n == 0:
        print("Kör!")
        return
    print(n, end=" ")
    nedrakning(n - 1)

nedrakning(3)
