# Die Preisliste fürs Schulfest. Die Preise
# bleiben in Cent; geteilt durch 100 wird
# erst beim Ausgeben.
limonade = 85
keks = 30
schal = 1200
summe = limonade + keks + schal

# :<16 füllt rechts vom Namen auf,
# :>6.2f setzt den Preis nach rechts
print(f"{'Limonade':<16}{limonade/100:>6.2f}")
print(f"{'Keks':<16}{keks/100:>6.2f}")
name = "Strickschal"
print(f"{name:<16}{schal/100:>6.2f}")
print("-" * 22)
print(f"{'Summe':<16}{summe/100:>6.2f}")
