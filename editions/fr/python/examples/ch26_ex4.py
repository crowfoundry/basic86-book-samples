noms = ["Pia", "Edgar", "Kris", "Benny"]
dates = ["03-14", "11-02", "11-02", "03-14"]
vus = set()
for nom, date in zip(noms, dates):
    if date in vus:
        print("Même anniversaire :", nom, date)
    vus.add(date)
print(len(vus), "anniversaires différents")
