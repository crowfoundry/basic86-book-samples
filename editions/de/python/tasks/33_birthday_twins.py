# AUFGABE: Geburtstagszwillinge
# PUNKTE: 10
# BUCH: 26
# ZIEL: Gib aus der Liste von Paaren (Name, Geburtstag) die Tage aus, die sich
# mehr als ein Mitglied teilt, mit den Namen, nach Datum sortiert; dann,
# wie viele verschiedene Monate vorkommen (mit einer
# set-Kurzschreibweise).
# ERWARTET:
# 03-14: Pia, Benny
# 11-02: Edgar, Lina, Kris
# Verschiedene Monate: 6
# ENDE
# Geburtstagszwillinge
mitglieder = [
    ("Pia", "03-14"), ("Edgar", "11-02"),
    ("Lina", "11-02"), ("Benny", "03-14"),
    ("Option", "07-30"), ("Kris", "11-02"),
    ("Oskar", "05-09"), ("Laura", "01-21"),
    ("Gus", "09-17"),
]

for name, datum in mitglieder:
    print(datum + ":", name)
# TODO: Sammle die Namen für jedes Datum in einem
# dict, gib nur geteilte Tage aus, sortiert, und
# zähl die verschiedenen Monate mit einer
# set-Kurzschreibweise.
