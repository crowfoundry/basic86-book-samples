# Grußkarten mit Standardwerten.
def karte(name, absender="deinem Club",
          breite=24):
    innen = breite - 2  # Platz zwischen den |
    rand = "+" + "-" * innen + "+"
    oben = "Alles Gute".center(innen)
    mitte = (name + "!").center(innen)
    unten = ("von " + absender).center(innen)
    print(rand)
    print("|" + oben + "|")
    print("|" + mitte + "|")
    print("|" + unten + "|")
    print(rand)


karte("Lina")
karte("Option", absender="Edgar")
karte("Pia", breite=18)
