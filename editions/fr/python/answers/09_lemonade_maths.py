# Le stand de limonade de Kris, en nombres
# entiers.
carafes = 4
ml_carafe = 1600
ml_verre = 250
prix = 85  # centimes pour un verre

limonade = carafes * ml_carafe
verres = limonade // ml_verre  # entiers
reste = limonade % ml_verre    # ce qui reste
recette = verres * prix

print("Limonade :", limonade, "ml")
print("Verres :", verres)
print("Reste dans la carafe :", reste, "ml")
print("Recette :", recette, "c")
print("Soit", recette // 100,
      "grosses pièces et", recette % 100, "c")
