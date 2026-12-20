biscuits = biscuits - 1  # right side first
biscuits += 1            # also -= *= /= //= %=
a, b = b, a              # swap
first, *rest = [1, 2, 3] # 1 and [2, 3]
type(x).__name__         # "int", "str", ...
print(int("12"), float("2.5"), str(12), bool(0))
