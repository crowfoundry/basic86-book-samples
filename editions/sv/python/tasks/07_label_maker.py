# UPPGIFT: Etikettmaskinen
# POÄNG: 10
# BOK: 8
# MÅL: Gör Options etikett: varje värde med namnet på sin sort. Gör sedan om
# åldern, som är skriven som text, till ett tal och lägg till ett.
# FÖRVÄNTAT:
# Namn: Option (str)
# Ålder: 4 (int)
# Vikt: 7.5 (float)
# Snäll hund: True (bool)
# Ålder nästa år: 5
# SLUT
# Options etikett
namn = "Option"
alder = 4
vikt = 7.5
snall_hund = True

print("Namn:", namn,
      "(" + type(namn).__name__ + ")")
# TODO: samma sak för alder, vikt och
# snall_hund.

alder_text = "4"
# TODO: den här raden stannar med ett
# TypeError. Rätta den.
print("Ålder nästa år:", alder_text + 1)
