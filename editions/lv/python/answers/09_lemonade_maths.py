# Krisa limonādes galdiņš, veselos skaitļos.
krugi = 4
krugs_ml = 1600
kruzite_ml = 250
cena = 85  # centi par vienu krūzīti

limonade = krugi * krugs_ml
kruzites = limonade // kruzite_ml  # veselas
atlicis = limonade % kruzite_ml    # pāri
ienemumi = kruzites * cena

print("Limonāde:", limonade, "ml")
print("Krūzītes:", kruzites)
print("Krūkā paliek:", atlicis, "ml")
print("Ieņēmumi:", ienemumi, "c")
print("Tas ir", ienemumi // 100,
      "monēta pa 100 c un",
      ienemumi % 100, "c")
