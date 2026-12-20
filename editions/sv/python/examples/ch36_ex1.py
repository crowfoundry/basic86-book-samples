def medel(betyg):
    return sum(betyg) // len(betyg)

assert medel([4, 6]) == 5, "4 och 6"
assert medel([9]) == 9, "bara 9"
assert medel([1, 2]) == 1.5, "1 och 2"
print("Alla kontroller gick igenom.")
