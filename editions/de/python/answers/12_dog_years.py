# Hundejahre: input gibt immer Text, also
# wird das Alter mit int() zur Zahl.
name = input("Name des Hundes? ")
alter = int(input("Alter? "))

print(name, "ist", alter, "Menschenjahre und",
      alter * 7, "Hundejahre alt.")
print("Nächstes Jahr:", (alter + 1) * 7)
