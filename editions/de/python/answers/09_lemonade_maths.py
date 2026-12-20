# Kris' Limonadenstand, in ganzen Zahlen.
kruege = 4
krug_ml = 1600
becher_ml = 250
preis = 85  # Cent für einen Becher

limonade = kruege * krug_ml
becher = limonade // becher_ml  # ganze Becher
uebrig = limonade % becher_ml   # was übrig ist
einnahmen = becher * preis

print("Limonade:", limonade, "ml")
print("Becher:", becher)
print("Übrig im Krug:", uebrig, "ml")
print("Einnahmen:", einnahmen, "c")
print("Das sind", einnahmen // 100,
      "große Münzen und", einnahmen % 100, "c")
