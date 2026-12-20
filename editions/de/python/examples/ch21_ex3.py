def ist_gerade(n):
    return n % 2 == 0

for n in range(1, 5):
    if ist_gerade(n):
        print(n, "ist gerade")
