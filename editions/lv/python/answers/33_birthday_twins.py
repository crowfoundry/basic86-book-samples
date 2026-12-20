# Dzimšanas dienas dvīņi: kuri datumi kopīgi?
dalibnieki = [
    ("Pija", "03-14"), ("Edgars", "11-02"),
    ("Līna", "11-02"), ("Benijs", "03-14"),
    ("Opcija", "07-30"), ("Kriss", "11-02"),
    ("Oskars", "05-09"), ("Laura", "01-21"),
    ("Guss", "09-17"),
]

# vārdnīca no katra datuma uz vārdu sarakstu
pec_datuma = {}
for vards, datums in dalibnieki:
    if datums not in pec_datuma:
        pec_datuma[datums] = []
    pec_datuma[datums].append(vards)

for datums in sorted(pec_datuma):
    vardi = pec_datuma[datums]
    if len(vardi) > 1:
        print(f"{datums}:", ", ".join(vardi))

# kopa katru mēnesi patur tikai vienreiz
menesi = {datums[:2]
          for vards, datums in dalibnieki}
print("Dažādi mēneši:", len(menesi))
