import zm801

def einfuege_sortieren(karten,
                       erzaehlen=False):
    hand = karten[:]
    for i in range(1, len(hand)):
        j = i
        while j > 0 and hand[j - 1] > hand[j]:
            hand[j - 1], hand[j] = (
                hand[j], hand[j - 1])
            j -= 1
        if erzaehlen:
            print(hand)
    return hand

einfuege_sortieren([5, 2, 8, 1],
                   erzaehlen=True)
assert einfuege_sortieren([]) == []
assert (einfuege_sortieren([3, 3, 1])
        == [1, 3, 3])
wuerfel = zm801.random(2026)
for test in range(200):
    groesse = wuerfel.randint(0, 12)
    karten = [wuerfel.randint(1, 50)
              for k in range(groesse)]
    meins = einfuege_sortieren(karten)
    assert meins == sorted(karten)
print("202 Prüfungen bestanden.")
