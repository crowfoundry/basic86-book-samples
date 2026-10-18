# Kris's lemonade stand, in whole numbers.
jugs = 4
jug_ml = 1600
cup_ml = 250
price = 85  # cents for one cup

lemonade = jugs * jug_ml
cups = lemonade // cup_ml    # whole cups
left = lemonade % cup_ml     # what is left
takings = cups * price

print("Lemonade:", lemonade, "ml")
print("Cups:", cups)
print("Left in the jug:", left, "ml")
print("Takings:", takings, "c")
print("That is", takings // 100,
      "big coins and", takings % 100, "c")
