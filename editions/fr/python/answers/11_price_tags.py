# La liste des prix de la kermesse. Les prix
# restent en centimes ; on ne divise par 100
# que pour afficher.
limonade = 85
biscuit = 30
echarpe = 1200
total = limonade + biscuit + echarpe

# :<16 complète le nom à droite,
# :>6.2f met le prix à droite
print(f"{'Limonade':<16}{limonade/100:>6.2f}")
print(f"{'Biscuit':<16}{biscuit/100:>6.2f}")
nom = "Écharpe tricotée"
print(f"{nom:<16}{echarpe/100:>6.2f}")
print("-" * 22)
print(f"{'Total':<16}{total/100:>6.2f}")
