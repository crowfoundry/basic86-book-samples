def faktorials(n):
    if n == 1:
        return 1
    return n * faktorials(n - 1)

for n in range(3, 6):
    print(f"{n}! = {faktorials(n)}")
