def countdown(n):
    if n == 0:
        print("Go!")
        return
    print(n, end=" ")
    countdown(n - 1)

countdown(3)
