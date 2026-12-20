# Il banco della limonata di Kris, in interi.
caraffe = 4
ml_caraffa = 1600
ml_bicchiere = 250
prezzo = 85  # centesimi per un bicchiere

limonata = caraffe * ml_caraffa
bicchieri = limonata // ml_bicchiere  # interi
avanzo = limonata % ml_bicchiere  # avanza
incasso = bicchieri * prezzo

print("Limonata:", limonata, "ml")
print("Bicchieri:", bicchieri)
print("Avanzo nella caraffa:", avanzo, "ml")
print("Incasso:", incasso, "cent")
print("Cioè", incasso // 100,
      "monete grosse e", incasso % 100, "cent")
