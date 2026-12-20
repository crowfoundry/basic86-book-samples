# Der Jackenberater: erst die Kleidung,
# dann eine eigene Frage zum Regen.
temperatur = int(input())
regen = input() == "ja"

if temperatur < 5:
    rat = "Wintermantel"
elif temperatur < 13:
    rat = "Jacke"
else:
    rat = "T-Shirt"

if regen:
    rat = rat + " und ein Regenschirm"

wetter = "Regen" if regen else "trocken"
print(f"{temperatur} Grad, {wetter}:",
      rat + ".")
