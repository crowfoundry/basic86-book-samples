# Zwei Listen, nicht zwei Schilder an einer.
pia_liste = ["Garn", "Stricknadeln"]
# .copy() macht eine neue Liste: Edgars eigene
edgar_liste = pia_liste.copy()
edgar_liste.append("kariertes Papier")

print("Pia:", ", ".join(pia_liste))
print("Edgar:", ", ".join(edgar_liste))
print("Dieselbe Liste?",
      edgar_liste is pia_liste)
