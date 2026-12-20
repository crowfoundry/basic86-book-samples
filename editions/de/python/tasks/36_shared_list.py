# AUFGABE: Die geteilte Liste
# PUNKTE: 10
# BUCH: 28
# ZIEL: Edgar hat Pias Einkaufsliste kopiert und kariertes Papier
# dazugeschrieben, und jetzt steht es auch auf Pias Liste. Repariere das
# mit einer einzigen Änderung, sodass jeder seine eigene Liste hat, und
# gib aus, ob die beiden Namen auf dieselbe Liste zeigen.
# ERWARTET:
# Pia: Garn, Stricknadeln
# Edgar: Garn, Stricknadeln, kariertes Papier
# Dieselbe Liste? False
# ENDE
# Die geteilte Liste
pia_liste = ["Garn", "Stricknadeln"]
edgar_liste = pia_liste
edgar_liste.append("kariertes Papier")

print("Pia:", ", ".join(pia_liste))
print("Edgar:", ", ".join(edgar_liste))
# TODO: Gib aus, ob beide Namen an einer Liste
# hängen.
