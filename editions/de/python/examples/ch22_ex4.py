def karte(name, absender="deinem Club",
          breite=24):
    print("-" * breite)
    print(f"Alles Gute, {name}!")
    print(f"Von {absender}.")

karte("Lina")
karte(breite=16, absender="Edgar",
      name="Option")
