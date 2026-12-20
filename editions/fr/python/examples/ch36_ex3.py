import zm801

def tri_insertion(cartes, parler=False):
    main = cartes[:]
    for i in range(1, len(main)):
        j = i
        while j > 0 and main[j - 1] > main[j]:
            main[j - 1], main[j] = (
                main[j], main[j - 1])
            j -= 1
        if parler:
            print(main)
    return main

tri_insertion([5, 2, 8, 1], parler=True)
assert tri_insertion([]) == []
assert tri_insertion([3, 3, 1]) == [1, 3, 3]
de = zm801.random(2026)
for essai in range(200):
    taille = de.randint(0, 12)
    cartes = [de.randint(1, 50)
              for k in range(taille)]
    le_mien = tri_insertion(cartes)
    assert le_mien == sorted(cartes)
print("202 vérifications réussies.")
