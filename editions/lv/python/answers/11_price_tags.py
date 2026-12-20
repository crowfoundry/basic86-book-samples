# Tirdziņa cenrādis. Cenas paliek centos;
# ar 100 dalām tikai izvadot.
limonade = 85
cepums = 30
salle = 1200
kopsumma = limonade + cepums + salle

# :<16 papildina nosaukumu labajā pusē,
# :>6.2f noliek cenu pa labi
print(f"{'Limonāde':<16}{limonade/100:>6.2f}")
print(f"{'Cepums':<16}{cepums/100:>6.2f}")
vards = "Adīta šalle"
print(f"{vards:<16}{salle/100:>6.2f}")
print("-" * 22)
print(f"{'Kopā':<16}{kopsumma/100:>6.2f}")
