# Options Etikett: jeder Wert und seine Art.
name = "Option"
alter = 4
gewicht = 7.5
braver_hund = True

print("Name:", name,
      "(" + type(name).__name__ + ")")
print("Alter:", alter,
      "(" + type(alter).__name__ + ")")
print("Gewicht:", gewicht,
      "(" + type(gewicht).__name__ + ")")
print("Braver Hund:", braver_hund,
      "(" + type(braver_hund).__name__ + ")")

# als Text getippt: erst in eine Zahl umwandeln
alter_text = "4"
print("Alter nächstes Jahr:",
      int(alter_text) + 1)
