# UPPGIFT: Prislappar
# POÄNG: 10
# BOK: 11
# MÅL: Skriv ut marknadens prislista med namnen till vänster och priserna
# till höger med två decimaler. Håll priserna i cent och dela med 100
# först när du skriver ut.
# FÖRVÄNTAT:
# Saft              0.85
# Kex               0.30
# Stickad halsduk  12.00
# ----------------------
# Summa            13.15
# SLUT
# Marknadens prislista, i cent
saft = 85
kexet = 30
halsduk = 1200
totalt = saft + kexet + halsduk

print(f"{'Saft':<16}{saft / 100}")
# TODO: sätt varje pris till höger med två
# decimaler, lägg till de andra raderna och
# summan.
