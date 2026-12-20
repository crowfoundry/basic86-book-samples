# Kris's lemonade stand, in whole numbers.
jugs = 4
jug_oz = 64   # fluid ounces in one jug
cup_oz = 10
price = 85  # cents for one cup

lemonade = jugs * jug_oz
cups = lemonade // cup_oz    # whole cups
left = lemonade % cup_oz     # what is left
takings = cups * price

print("Lemonade:", lemonade, "fl oz")
print("Cups:", cups)
print("Left in the jug:", left, "fl oz")
print("Takings:", takings, "c")
print("That is", takings // 100,
      "big coins and", takings % 100, "c")
