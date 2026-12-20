def nedrakning(n):
    print("(startar)")
    while n > 0:
        yield n
        n -= 1
    print("(klar)")

raket = nedrakning(3)
print(next(raket))
print("Pia smuttar på sitt te.")
print(next(raket))
print(next(raket))
print(next(raket))
