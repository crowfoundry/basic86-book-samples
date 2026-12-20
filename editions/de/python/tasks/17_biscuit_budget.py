# AUFGABE: Das Keksbudget
# PUNKTE: 10
# BUCH: 15
# ZIEL: Option hat 20 Kekse und frisst 3 am Tag. Gib nach jedem ganzen Tag
# aus, wie viele noch da sind, solange es reicht, dann die Zeile fürs
# Wochenende.
# ERWARTET:
# Tag 1: noch 17
# Tag 2: noch 14
# Tag 3: noch 11
# Tag 4: noch 8
# Tag 5: noch 5
# Tag 6: noch 2
# 2 bleiben fürs Wochenende
# ENDE
# Options Kekse
kekse = 20
pro_tag = 3
tag = 0
# TODO: Wiederhole, solange genug Kekse da sind.
kekse = kekse - pro_tag
tag = tag + 1
print(f"Tag {tag}: noch {kekse}")
