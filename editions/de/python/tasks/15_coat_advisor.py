# AUFGABE: Der Jackenberater
# PUNKTE: 10
# BUCH: 14
# ZIEL: Lies die Temperatur und ob es regnet (ja oder nein). Unter 5:
# Wintermantel; unter 13: Jacke; sonst T-Shirt. Wenn es regnet, häng
# „und ein Regenschirm" an. Gib die Temperatur aus, Regen oder trocken,
# und den Rat.
# EINGABE:
# 12
# ja
# ENDE
# ERWARTET:
# 12 Grad, Regen: Jacke und ein Regenschirm.
# ENDE
# Der Jackenberater
temperatur = int(input())
regen = input() == "ja"

if temperatur < 5:
    rat = "Wintermantel"
else:
    rat = "T-Shirt"
# TODO: eine Jacke unter 13 und ein Regenschirm,
# wenn es regnet.

wetter = "Regen" if regen else "trocken"
print(f"{temperatur} Grad, {wetter}:",
      rat + ".")
