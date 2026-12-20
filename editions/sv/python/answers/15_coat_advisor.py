# Jackrådgivaren: kläderna först, sedan
# en separat fråga om regnet.
temperatur = int(input())
regnar = input() == "ja"

if temperatur < 5:
    forslag = "vinterjacka"
elif temperatur < 13:
    forslag = "jacka"
else:
    forslag = "t-shirt"

if regnar:
    forslag = forslag + " och ett paraply"

vader = "regn" if regnar else "uppehåll"
print(f"{temperatur} grader, {vader}:",
      forslag + ".")
