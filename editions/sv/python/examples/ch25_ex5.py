roster = ["äpplen", "kringlor", "äpplen",
          "morötter", "äpplen", "kringlor"]
antal = {}
for sak in roster:
    antal[sak] = antal.get(sak, 0) + 1
print(antal)
