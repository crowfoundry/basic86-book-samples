# Geburtstagszwillinge: Welche Tage teilen
# sich mehrere?
mitglieder = [
    ("Pia", "03-14"), ("Edgar", "11-02"),
    ("Lina", "11-02"), ("Benny", "03-14"),
    ("Option", "07-30"), ("Kris", "11-02"),
    ("Oskar", "05-09"), ("Laura", "01-21"),
    ("Gus", "09-17"),
]

# ein dict von jedem Datum zu einer Namensliste
nach_datum = {}
for name, datum in mitglieder:
    if datum not in nach_datum:
        nach_datum[datum] = []
    nach_datum[datum].append(name)

for datum in sorted(nach_datum):
    namen = nach_datum[datum]
    if len(namen) > 1:
        print(f"{datum}:", ", ".join(namen))

# ein set behält jeden Monat nur einmal
monate = {datum[:2]
          for name, datum in mitglieder}
print("Verschiedene Monate:", len(monate))
