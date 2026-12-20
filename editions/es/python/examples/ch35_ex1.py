def cuenta_atras(n):
    if n == 0:
        print("¡Ya!")
        return
    print(n, end=" ")
    cuenta_atras(n - 1)

cuenta_atras(3)
