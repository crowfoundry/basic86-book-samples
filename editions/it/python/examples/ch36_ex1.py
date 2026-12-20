def media(voti):
    return sum(voti) // len(voti)

assert media([4, 6]) == 5, "4 e 6"
assert media([9]) == 9, "solo 9"
assert media([1, 2]) == 1.5, "1 e 2"
print("Tutti i controlli superati.")
