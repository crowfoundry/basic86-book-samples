import zm801

def ordenar_insercion(cartas, hablar=False):
    mano = cartas[:]
    for i in range(1, len(mano)):
        j = i
        while j > 0 and mano[j - 1] > mano[j]:
            mano[j - 1], mano[j] = (
                mano[j], mano[j - 1])
            j -= 1
        if hablar:
            print(mano)
    return mano

ordenar_insercion([5, 2, 8, 1], hablar=True)
assert ordenar_insercion([]) == []
assert ordenar_insercion([3, 3, 1]) == [
    1, 3, 3]
dado = zm801.random(2026)
for prueba in range(200):
    tamano = dado.randint(0, 12)
    cartas = [dado.randint(1, 50)
              for k in range(tamano)]
    mio = ordenar_insercion(cartas)
    assert mio == sorted(cartas)
print("202 comprobaciones superadas.")
