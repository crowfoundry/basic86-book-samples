# AUFGABE: Der Etikettenmacher
# PUNKTE: 10
# BUCH: 8
# ZIEL: Mach Options Etikett: jeden Wert mit dem Namen seiner Art. Dann
# verwandle das Alter, das als Text getippt wurde, in eine Zahl und zähl
# eins dazu.
# ERWARTET:
# Name: Option (str)
# Alter: 4 (int)
# Gewicht: 7.5 (float)
# Braver Hund: True (bool)
# Alter nächstes Jahr: 5
# ENDE
# Options Etikett
name = "Option"
alter = 4
gewicht = 7.5
braver_hund = True

print("Name:", name,
      "(" + type(name).__name__ + ")")
# TODO: dasselbe für alter, gewicht und braver_hund.

alter_text = "4"
# TODO: Diese Zeile bricht mit einem TypeError ab.
# Repariere sie.
print("Alter nächstes Jahr:", alter_text + 1)
