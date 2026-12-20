def conto_alla_rovescia(n):
    print("(si parte)")
    while n > 0:
        yield n
        n -= 1
    print("(finito)")

razzo = conto_alla_rovescia(3)
print(next(razzo))
print("Pia beve un sorso di tè.")
print(next(razzo))
print(next(razzo))
print(next(razzo))
