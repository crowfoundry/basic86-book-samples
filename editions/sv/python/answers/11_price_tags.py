# Marknadens prislista. Priserna förblir
# cent; vi delar med 100 bara när vi skriver.
saft = 85
kexet = 30
halsduk = 1200
totalt = saft + kexet + halsduk

# :<16 fyller ut namnet till höger,
# :>6.2f ställer priset till höger
print(f"{'Saft':<16}{saft/100:>6.2f}")
print(f"{'Kex':<16}{kexet/100:>6.2f}")
namn = "Stickad halsduk"
print(f"{namn:<16}{halsduk/100:>6.2f}")
print("-" * 22)
print(f"{'Summa':<16}{totalt/100:>6.2f}")
