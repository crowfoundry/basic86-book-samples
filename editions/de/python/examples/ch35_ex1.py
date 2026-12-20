def countdown(n):
    if n == 0:
        print("Los!")
        return
    print(n, end=" ")
    countdown(n - 1)

countdown(3)
