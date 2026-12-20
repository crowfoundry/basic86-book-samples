# Kris saftstånd, i heltal.
kannor = 4
kanna_ml = 1600
kopp_ml = 250
pris = 85  # cent för en mugg

saft = kannor * kanna_ml
koppar = saft // kopp_ml    # hela muggar
kvar = saft % kopp_ml       # det som blir över
intakter = koppar * pris

print("Saft:", saft, "ml")
print("Muggar:", koppar)
print("Kvar i kannan:", kvar, "ml")
print("Intäkter:", intakter, "c")
print("Det blir", intakter // 100,
      "stora mynt och", intakter % 100, "c")
