# UPPGIFT: Jackrådgivaren
# POÄNG: 10
# BOK: 14
# MÅL: Läs in temperaturen och om det regnar (ja eller nej). Under 5:
# vinterjacka; under 13: jacka; annars t-shirt. Om det regnar, lägg till
# "och ett paraply". Skriv ut temperaturen, regn eller uppehåll, och
# rådet.
# INDATA:
# 12
# ja
# SLUT
# FÖRVÄNTAT:
# 12 grader, regn: jacka och ett paraply.
# SLUT
# Jackrådgivaren
temperatur = int(input())
regnar = input() == "ja"

if temperatur < 5:
    forslag = "vinterjacka"
else:
    forslag = "t-shirt"
# TODO: en jacka under 13, och ett paraply
# när det regnar.

vader = "regn" if regnar else "uppehåll"
print(f"{temperatur} grader, {vader}:",
      forslag + ".")
