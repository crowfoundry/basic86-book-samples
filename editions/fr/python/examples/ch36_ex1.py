def moyenne(notes):
    return sum(notes) // len(notes)

assert moyenne([4, 6]) == 5, "4 et 6"
assert moyenne([9]) == 9, "juste 9"
assert moyenne([1, 2]) == 1.5, "1 et 2"
print("Toutes les vérifications passent.")
