import zm801

def insertion_sort(cards, talk=False):
    hand = cards[:]
    for i in range(1, len(hand)):
        j = i
        while j > 0 and hand[j - 1] > hand[j]:
            hand[j - 1], hand[j] = (
                hand[j], hand[j - 1])
            j -= 1
        if talk:
            print(hand)
    return hand

insertion_sort([5, 2, 8, 1], talk=True)
assert insertion_sort([]) == []
assert insertion_sort([3, 3, 1]) == [1, 3, 3]
dice = zm801.random(2026)
for test in range(200):
    size = dice.randint(0, 12)
    cards = [dice.randint(1, 50)
             for k in range(size)]
    mine = insertion_sort(cards)
    assert mine == sorted(cards)
print("202 checks passed.")
