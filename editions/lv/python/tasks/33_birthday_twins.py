# UZDEVUMS: Dzimšanas dienas dvīņi
# PUNKTI: 10
# GRĀMATA: 26
# MĒRĶIS: No pāru (vārds, dzimšanas diena) saraksta izvadi datumus, kas ir
# vairākiem dalībniekiem, ar viņu vārdiem, sakārtotus pēc datuma; tad
# --- cik dažādu mēnešu tur ir (ar kopas izteiksmi).
# SAGAIDĀMS:
# 03-14: Pija, Benijs
# 11-02: Edgars, Līna, Kriss
# Dažādi mēneši: 6
# BEIGAS
# Dzimšanas dienas dvīņi
dalibnieki = [
    ("Pija", "03-14"), ("Edgars", "11-02"),
    ("Līna", "11-02"), ("Benijs", "03-14"),
    ("Opcija", "07-30"), ("Kriss", "11-02"),
    ("Oskars", "05-09"), ("Laura", "01-21"),
    ("Guss", "09-17"),
]

for vards, datums in dalibnieki:
    print(datums + ":", vards)
# TODO: savāc katra datuma vārdus vārdnīcā, izvadi
# tikai kopīgos datumus, sakārtotus, tad ar kopas
# izteiksmi saskaiti dažādos mēnešus.
