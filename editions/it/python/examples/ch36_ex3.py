import zm801

def ordina_carte(carte, parla=False):
    mano = carte[:]
    for i in range(1, len(mano)):
        j = i
        while j > 0 and mano[j - 1] > mano[j]:
            mano[j - 1], mano[j] = (
                mano[j], mano[j - 1])
            j -= 1
        if parla:
            print(mano)
    return mano

ordina_carte([5, 2, 8, 1], parla=True)
assert ordina_carte([]) == []
assert ordina_carte([3, 3, 1]) == [1, 3, 3]
dado = zm801.random(2026)
for prova in range(200):
    misura = dado.randint(0, 12)
    carte = [dado.randint(1, 50)
             for k in range(misura)]
    mio = ordina_carte(carte)
    assert mio == sorted(carte)
print("202 controlli superati.")
