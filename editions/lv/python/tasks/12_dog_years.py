# UZDEVUMS: Suņa gadi
# PUNKTI: 10
# GRĀMATA: 12
# MĒRĶIS: Pajautā suņa vārdu un vecumu. Šajā uzdevumā vienam gadam atbilst
# septiņi suņa gadi. Izvadi suņa vecumu šogad un nākamgad pēc šā
# aprēķina. Nospiežot TESTĒT, programma pati saņem pārbaudei sagatavotās
# atbildes.
# IEVADE:
# Opcija
# 4
# BEIGAS
# SAGAIDĀMS:
# Suņa vārds? Vecums? Opcija: 4 cilvēka gadi, 28 suņa gadi.
# Nākamgad: 35
# BEIGAS
# Suņa gadi
vards = input("Suņa vārds? ")
vecums = input("Vecums? ")
# TODO: kāpēc 4 reiz 7 te nav 28? Salabo to,
# tad izvadi arī nākamā gada suņa vecumu.
print(vards + ":", vecums, "cilvēka gadi,",
      vecums * 7, "suņa gadi.")
