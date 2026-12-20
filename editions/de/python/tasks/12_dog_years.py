# AUFGABE: Hundejahre
# PUNKTE: 10
# BUCH: 12
# ZIEL: Frag nach dem Namen und dem Alter eines Hundes. Für diese Aufgabe
# zählt jedes Kalenderjahr als sieben Hundejahre. Gib das Ergebnis für
# dieses Jahr und für nächstes Jahr aus. Beim Testen kommen die
# Antworten aus der Aufgabe. Achte deshalb auch auf den Wortlaut deiner
# Fragen.
# EINGABE:
# Option
# 4
# ENDE
# ERWARTET:
# Name des Hundes? Alter? Option ist 4 Menschenjahre und 28 Hundejahre alt.
# Nächstes Jahr: 35
# ENDE
# Hundejahre
name = input("Name des Hundes? ")
alter = input("Alter? ")
# TODO: Warum ist 4 mal 7 hier nicht 28? Repariere
# es und gib dann auch das Hundealter nächstes
# Jahr aus.
print(name, "ist", alter, "Menschenjahre und",
      alter * 7, "Hundejahre alt.")
