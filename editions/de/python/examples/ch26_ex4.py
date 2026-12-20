namen = ["Pia", "Edgar", "Kris", "Benny"]
daten = ["03-14", "11-02", "11-02", "03-14"]
gesehen = set()
for name, datum in zip(namen, daten):
    if datum in gesehen:
        print("Zwilling:", name, datum)
    gesehen.add(datum)
print(len(gesehen), "verschiedene Geburtstage")
