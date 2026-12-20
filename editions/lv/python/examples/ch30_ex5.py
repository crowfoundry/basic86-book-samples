brauceji = [("Pija", 52), ("Edgars", 47),
            ("Līna", 44)]
print(sorted(brauceji, key=lambda b: b[1]))
brauceji.sort(key=lambda b: b[0], reverse=True)
print(brauceji)
