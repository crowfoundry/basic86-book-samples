def creer_multiplicateur(n):
    def multiplier(x):
        return x * n
    return multiplier

double = creer_multiplicateur(2)
triple = creer_multiplicateur(3)
print(double(21), triple(5))
