# Hundår: input ger alltid text, så
# åldern görs om till ett tal med int().
namn = input("Hundens namn? ")
alder = int(input("Ålder? "))

print(namn, "är", alder, "i människoår och",
      alder * 7, "i hundår.")
print("Nästa år:", (alder + 1) * 7)
