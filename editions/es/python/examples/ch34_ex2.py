def cuenta_atras(n):
    print("(empiezo)")
    while n > 0:
        yield n
        n -= 1
    print("(he terminado)")

cohete = cuenta_atras(3)
print(next(cohete))
print("Pía da un sorbo de té.")
print(next(cohete))
print(next(cohete))
print(next(cohete))
