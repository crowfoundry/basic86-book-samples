import zm801

def kartot_ievietojot(kartis, runat=False):
    roka = kartis[:]
    for i in range(1, len(roka)):
        j = i
        while j > 0 and roka[j - 1] > roka[j]:
            roka[j - 1], roka[j] = (
                roka[j], roka[j - 1])
            j -= 1
        if runat:
            print(roka)
    return roka

kartot_ievietojot([5, 2, 8, 1], runat=True)
assert kartot_ievietojot([]) == []
assert (kartot_ievietojot([3, 3, 1])
        == [1, 3, 3])
kaulins = zm801.random(2026)
for tests in range(200):
    izmers = kaulins.randint(0, 12)
    kartis = [kaulins.randint(1, 50)
              for k in range(izmers)]
    manejais = kartot_ievietojot(kartis)
    assert manejais == sorted(kartis)
print("202 pārbaudes izturētas.")
