# Skottår från 1984 till 2028.
def ar_skottar(ar):
    if ar % 400 == 0:
        return True
    return ar % 4 == 0 and ar % 100 != 0


antal = 0
for ar in range(1984, 2029):
    if ar_skottar(ar):
        print(ar, end=" ")
        antal = antal + 1
print()
print(antal, "skottår")
