# Les nombres premiers de 1 à 50.
def est_premier(n):
    if n < 2:
        return False  # 0 et 1 : pas premiers
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False  # un diviseur
        d = d + 1
    return True


nombre = 0
for n in range(1, 51):
    if est_premier(n):
        print(n, end=" ")
        nombre = nombre + 1
print()
print(nombre, "nombres premiers")
