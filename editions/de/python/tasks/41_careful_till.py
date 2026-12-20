# AUFGABE: Die vorsichtige Kasse
# PUNKTE: 15
# BUCH: 33
# ZIEL: Lies sechs Preiszeilen. Wandle jede in einem try in ein int um;
# negative Preise erheben deinen eigenen ValueError("ein Preis ist nie
# negativ"). Melde falsche Zeilen mit dem Grund, zähl die guten zusammen
# und gib den teuersten aus.
# EINGABE:
# 85
# 8O
# 120
#
# -30
# 45
# ENDE
# ERWARTET:
# Zeile 2: '8O' ist kein Preis (invalid literal for int() with base 10: '8O')
# Zeile 4: '' ist kein Preis (invalid literal for int() with base 10: '')
# Zeile 5: '-30' ist kein Preis (ein Preis ist nie negativ)
# 3 Preise, Summe 250 c
# Am teuersten: 120 c
# ENDE
# Die vorsichtige Kasse
preise = []
for zahl in range(1, 7):
    zeile = input()
    # TODO: Fang den ValueError ab, lehne negative
    # Preise ab und melde falsche Zeilen.
    preise.append(int(zeile))

print(f"{len(preise)} Preise,",
      f"Summe {sum(preise)} c")
print(f"Am teuersten: {max(preise)} c")
