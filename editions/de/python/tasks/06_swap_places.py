# AUFGABE: Plätze tauschen
# PUNKTE: 5
# BUCH: 7
# ZIEL: Pia und Edgar tauschen die Plätze. Tausch die beiden Namen in einer
# Zeile, dann rück drei Plätze um einen nach links.
# ERWARTET:
# Vorher: Pia | Edgar
# Nachher: Edgar | Pia
# Plätze: Lina, Benny, Option
# Gerückt: Benny, Option, Lina
# ENDE
# Plätze tauschen
links = "Pia"
rechts = "Edgar"
print("Vorher:", links, "|", rechts)
# TODO: Tausch links und rechts in einer Zeile.
print("Nachher:", links, "|", rechts)

erster = "Lina"
zweiter = "Benny"
dritter = "Option"
print("Plätze:", erster + ",", zweiter + ",",
      dritter)
# TODO: Rück die drei Plätze um einen nach links.
print("Gerückt:", erster + ",", zweiter + ",",
      dritter)
