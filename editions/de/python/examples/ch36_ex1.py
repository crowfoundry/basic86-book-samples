def durchschnitt(noten):
    return sum(noten) // len(noten)

assert durchschnitt([4, 6]) == 5, "4 und 6"
assert durchschnitt([9]) == 9, "nur 9"
assert durchschnitt([1, 2]) == 1.5, "1 und 2"
print("Alle Prüfungen bestanden.")
