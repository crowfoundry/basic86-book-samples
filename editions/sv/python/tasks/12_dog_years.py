# UPPGIFT: Hundår
# POÄNG: 10
# BOK: 12
# MÅL: Fråga vad hunden heter och hur gammal den är. I den här uppgiften
# räknar vi sju hundår för varje kalenderår. Skriv ut resultatet för i
# år och för nästa år. Testet har egna svar på dina frågor, så följ
# frågornas ordalydelse.
# INDATA:
# Option
# 4
# SLUT
# FÖRVÄNTAT:
# Hundens namn? Ålder? Option är 4 i människoår och 28 i hundår.
# Nästa år: 35
# SLUT
# Hundår
namn = input("Hundens namn? ")
alder = input("Ålder? ")
# TODO: varför blir 4 gånger 7 inte 28 här?
# Rätta det, och skriv sedan ut hundåldern nästa
# år också.
print(namn, "är", alder, "i människoår och",
      alder * 7, "i hundår.")
