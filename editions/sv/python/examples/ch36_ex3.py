import zm801

def sortera_in(korten, prata=False):
    hand = korten[:]
    for i in range(1, len(hand)):
        j = i
        while j > 0 and hand[j - 1] > hand[j]:
            hand[j - 1], hand[j] = (
                hand[j], hand[j - 1])
            j -= 1
        if prata:
            print(hand)
    return hand

sortera_in([5, 2, 8, 1], prata=True)
assert sortera_in([]) == []
assert sortera_in([3, 3, 1]) == [1, 3, 3]
tarning = zm801.random(2026)
for prov in range(200):
    storlek = tarning.randint(0, 12)
    korten = [tarning.randint(1, 50)
              for k in range(storlek)]
    mitt = sortera_in(korten)
    assert mitt == sorted(korten)
print("202 kontroller gick igenom.")
