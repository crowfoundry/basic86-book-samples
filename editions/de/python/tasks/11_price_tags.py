# AUFGABE: Preisschilder
# PUNKTE: 10
# BUCH: 11
# ZIEL: Gib die Preisliste fürs Schulfest aus: Namen links, Preise rechts mit
# zwei Nachkommastellen. Behalte die Preise in Cent und teile erst beim
# Ausgeben durch 100.
# ERWARTET:
# Limonade          0.85
# Keks              0.30
# Strickschal      12.00
# ----------------------
# Summe            13.15
# ENDE
# Die Preisliste fürs Schulfest, in Cent
limonade = 85
keks = 30
schal = 1200
summe = limonade + keks + schal

print(f"{'Limonade':<16}{limonade / 100}")
# TODO: Setz jeden Preis mit zwei Nachkommastellen
# nach rechts, füg die anderen Zeilen und die
# Summe hinzu.
