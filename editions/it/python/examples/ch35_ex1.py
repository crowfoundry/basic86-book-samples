def conto_alla_rovescia(n):
    if n == 0:
        print("Via!")
        return
    print(n, end=" ")
    conto_alla_rovescia(n - 1)

conto_alla_rovescia(3)
