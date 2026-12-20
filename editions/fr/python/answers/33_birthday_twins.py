# Les jumeaux d'anniversaire : quelles dates
# sont partagées ?
membres = [
    ("Pia", "03-14"), ("Edgar", "11-02"),
    ("Lina", "11-02"), ("Benny", "03-14"),
    ("Option", "07-30"), ("Kris", "11-02"),
    ("Oskar", "05-09"), ("Laura", "01-21"),
    ("Gus", "09-17"),
]

# un dict de chaque date vers ses prénoms
par_date = {}
for nom, date in membres:
    if date not in par_date:
        par_date[date] = []
    par_date[date].append(nom)

for date in sorted(par_date):
    noms = par_date[date]
    if len(noms) > 1:
        print(f"{date} :", ", ".join(noms))

# un ensemble ne garde chaque mois qu'une fois
mois = {date[:2] for nom, date in membres}
print("Mois différents :", len(mois))
