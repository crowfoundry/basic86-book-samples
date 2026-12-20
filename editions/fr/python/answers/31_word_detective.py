# Le détective des mots : les mots, le plus
# long, ceux qui se lisent pareil dans les
# deux sens, les voyelles.
phrase = ("Pia a vu un kayak sur un radar "
          + "puis Option a fait un super saut")
mots = phrase.split()
print("Mots :", len(mots))

le_plus_long = ""
for mot in mots:
    if len(mot) > len(le_plus_long):
        le_plus_long = mot
print("Le plus long :", le_plus_long)

pareils = []
for mot in mots:
    # [::-1] lit le mot à l'envers
    if len(mot) > 1 and mot == mot[::-1]:
        pareils.append(mot)
print("Pareils dans les deux sens :",
      " ".join(pareils))

voyelles = 0
for c in phrase.lower():
    if c in "aeiou":
        voyelles = voyelles + 1
print("Voyelles :", voyelles)
