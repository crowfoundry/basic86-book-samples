# Gemelli di compleanno: date in comune?
membri = [
    ("Pia", "03-14"), ("Edgar", "11-02"),
    ("Lina", "11-02"), ("Benny", "03-14"),
    ("Option", "07-30"), ("Kris", "11-02"),
    ("Oskar", "05-09"), ("Laura", "01-21"),
    ("Gus", "09-17"),
]

# un dict da ogni data a una lista di nomi
per_data = {}
for nome, data in membri:
    if data not in per_data:
        per_data[data] = []
    per_data[data].append(nome)

for data in sorted(per_data):
    nomi = per_data[data]
    if len(nomi) > 1:
        print(f"{data}:", ", ".join(nomi))

# un insieme tiene ogni mese una volta sola
mesi = {data[:2] for nome, data in membri}
print("Mesi diversi:", len(mesi))
