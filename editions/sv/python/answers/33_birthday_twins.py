# Födelsedagstvillingar: vilka datum delas?
medlemmar = [
    ("Pia", "03-14"), ("Edgar", "11-02"),
    ("Lina", "11-02"), ("Benny", "03-14"),
    ("Option", "07-30"), ("Kris", "11-02"),
    ("Oskar", "05-09"), ("Laura", "01-21"),
    ("Gus", "09-17"),
]

# en dict från varje datum till en namnlista
per_datum = {}
for namn, datum in medlemmar:
    if datum not in per_datum:
        per_datum[datum] = []
    per_datum[datum].append(namn)

for datum in sorted(per_datum):
    namnen = per_datum[datum]
    if len(namnen) > 1:
        print(f"{datum}:", ", ".join(namnen))

# en mängd håller varje månad bara en gång
manader = {d[:2] for n, d in medlemmar}
print("Olika månader:", len(manader))
