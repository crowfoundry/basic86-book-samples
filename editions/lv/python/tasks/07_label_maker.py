# UZDEVUMS: Etiķešu taisītājs
# PUNKTI: 10
# GRĀMATA: 8
# MĒRĶIS: Uztaisi Opcijas etiķeti: katru vērtību ar tās veida nosaukumu. Tad
# vecumu, kas ierakstīts kā teksts, pārvērt skaitlī un pieskaiti vienu.
# SAGAIDĀMS:
# Vārds: Opcija (str)
# Vecums: 4 (int)
# Svars: 7.5 (float)
# Labs suns: True (bool)
# Vecums nākamgad: 5
# BEIGAS
# Opcijas etiķete
vards = "Opcija"
vecums = 4
svars = 7.5
labs_suns = True

print("Vārds:", vards, "(" + type(vards).__name__ + ")")
# TODO: to pašu vecumam, svaram un labs_suns.

vecums_teksta = "4"
# TODO: šī rinda apstājas ar TypeError. Salabo to.
print("Vecums nākamgad:", vecums_teksta + 1)
