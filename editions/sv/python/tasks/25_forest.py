# UPPGIFT: Skogen
# POÄNG: 10
# BOK: 20
# MÅL: Skriv rita_trad(x, hojd): en orange stam, 4 bred, från marken (y = 90)
# och hojd pixlar uppåt, och en ifylld grön cirkel med radien 8 överst.
# Plantera fem träd vid x = 20, 50, 80, 110 och 140 med höjderna 20, 30,
# 25, 35 och 15, och skriv sedan ut hur många.
# FÖRVÄNTAT:
# 5 träd planterade
# SLUT
# Edgars skog
import zm801

zm801.screen()
# ett träd, utskrivet för hand
zm801.rect(18, 70, 4, 20, 6, fill=True)
zm801.circle(20, 70, 8, 2, fill=True)
# TODO: gör om trädet till rita_trad(x, hojd)
# och plantera alla fem träden med den.
print("1 träd planterat")
